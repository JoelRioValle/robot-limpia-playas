# 4. Programación e interfaz

## Arquitectura

<figure class="diagram"><a href="assets/diagramas/arquitectura-software.svg"><img src="assets/diagramas/arquitectura-software.svg" alt="Arquitectura del software: app, firmware de la placa A y firmware de la placa B con sus módulos"></a><figcaption>Figura 23. Módulos del firmware y mensajes entre la app y las dos placas.</figcaption></figure>

El firmware está escrito en **MicroPython** (integración V8.2) y corre como dos programas independientes, uno por ESP32-C3 SuperMini:

- **Placa A** (`firmware/placa_a/main.py`) es la única con Bluetooth. Publica un servicio BLE compatible con HM-10, interpreta las órdenes de texto de la app, controla la conducción diferencial con rampas de aceleración (TB1) y coordina a la placa B por UART. Cada segundo envía a la app un resumen del estado.
- **Placa B** (`firmware/placa_b/main.py`) no anuncia Bluetooth. Recibe por UART la orden de la escobilla y las operaciones de calibración, acciona TB2, cuenta las latas con el sensor IR, las clasifica con el TCS230 y devuelve su estado a la placa A.

## Protocolo de comandos

Cada orden de la app es texto terminado en `;`.

| Orden | Acción |
|---|---|
| `D:F;` `D:B;` `D:L;` `D:R;` | Avanzar, retroceder, girar a la izquierda o a la derecha |
| `D:FL;` `D:FR;` `D:BL;` `D:BR;` | Avance o retroceso en diagonal |
| `S;` | Soltar el mando: detiene las orugas, la escobilla sigue igual |
| `B:1;` / `B:0;` | Encender / apagar la escobilla |
| `V:55;` | Velocidad máxima en % (0–100; inicial 95 %) |
| `J:x,y;` · `{"x":…,"y":…}` | Joystick analógico (±100) |
| `STOP;` | Paro total: orugas y escobilla |
| `CAL:A;` / `CAL:B;` | Guardar la referencia de color del tipo A o del tipo B con la lata frente al sensor |
| `RESET;` | Poner en cero los conteos (conserva las referencias de color) |
| `INFO;` | Imprimir el estado completo en la consola |

Las órdenes de dirección deben repetirse mientras se mantiene el botón: si no llega una nueva en 600 ms (350 ms en modo flechas, 800 ms en joystick) las orugas se detienen solas.

**Enlace entre placas.** UART1 a 115200 baud (TX GPIO21, RX GPIO20). Cada trama es `@{JSON}*CRC16\n`; el CRC-16 descarta tramas dañadas por ruido.

| Trama | Sentido | Contenido | Periodo |
|---|---|---|---|
| `H` (latido) | A → B | Orden de escobilla `b` (0/1) | 200 ms |
| `OP` | A → B | `CAL_A`, `CAL_B` o `RESET` con identificador | Bajo demanda; reintento cada 400 ms, hasta 6.5 s |
| `S` (estado) | B → A | Conteos, IR, escobilla, tipo, frecuencias R G B C, calibración | 400 ms |
| `ACK` | B → A | Resultado de la operación (`OK` o `ERR` y motivo) | Al terminar |

Cada placa genera un identificador de sesión al arrancar, y cada trama lleva un número de secuencia. Así, un mensaje viejo o repetido no reactiva la escobilla ni repite una calibración.

**Estado mostrado en la app** (líneas de ≤ 20 bytes): `TOTAL`, `A`, `B`, `U` (latas contadas por tipo), `IR`, `BR` (escobilla), `VL` y `VR` (velocidad de cada oruga), `TIPO`, `LINK_B`, `CAL`, `REFS`, `FR`, `FG`, `FB` y `FC` (frecuencias del sensor de color) y `MSG`.

## Clasificación y conteo de latas

**Conteo.** Cada transición del IR de libre a ocupado, estable durante 60 ms, suma una lata a `TOTAL` y abre un evento. Mientras el evento sigue abierto, cada ciclo de color intenta clasificar la lata. Si se libera el IR o pasan 4 s sin una clasificación concluyente, la lata se cuenta como `U` (desconocida).

**Lectura de color.** Por cada filtro (R, G, B y claro C) se espera 100 ms a que la salida se estabilice, sin bloquear el lazo. Después se miden tres periodos completos con `time_pulse_us` y se toma la mediana; el filtro necesita al menos dos lecturas válidas. Una lectura fallida nunca se sustituye por cero ni por un dato viejo.

**Clasificación.** Se comparan las proporciones R/C, G/C y B/C con las referencias A y B. Las proporciones no cambian si toda la luz sube o baja en la misma medida. Se elige la referencia más cercana por distancia RMS, siempre que se cumplan cuatro condiciones:

| Condición | Valor | Si falla |
|---|---|---|
| Separación entre referencias A y B | ≥ 0.04 | `REF_PARECIDAS` |
| Luz suficiente (canal C) | ≥ 100 Hz y ≥ 10 % del C de la referencia | `SIN_LUZ` |
| Distancia a la referencia elegida | ≤ min(0.12, 0.45 · separación) | `DUDOSO` |
| Diferencia entre las distancias a A y a B | ≥ max(0.015, 0.15 · separación) | `DUDOSO` |

**Calibración.** Con `CAL:A;` o `CAL:B;` se apaga la escobilla y se bloquean las orugas. La placa B toma tres lecturas válidas, guarda la mediana de cada canal como referencia y la escribe en la memoria flash (`calibracion_latas_v8.json`), de modo que se conserva al apagar el robot. Si en 4.5 s no obtiene lecturas, responde `ERR CAL_SIN_LECTURAS`.

## Diagramas de flujo

<figure class="diagram"><a href="assets/diagramas/flujo-firmware.svg"><img src="assets/diagramas/flujo-firmware.svg" alt="Diagrama de flujo del lazo principal de la placa A"></a><figcaption>Figura 24. Lazo principal de la placa A (`RobotA.paso`, cada 2 ms).</figcaption></figure>

<figure class="diagram"><a href="assets/diagramas/flujo-firmware-b.svg"><img src="assets/diagramas/flujo-firmware-b.svg" alt="Diagrama de flujo del lazo principal de la placa B"></a><figcaption>Figura 25. Lazo principal de la placa B (`RobotB.paso`, cada 2 ms).</figcaption></figure>

## Organización en funciones

**Placa A**

| Clase o función | Entrada | Salida | Propósito |
|---|---|---|---|
| `EnlaceUART` · `enviar`, `atender_tx`, `recibir`, `crc` | Diccionarios / bytes UART | Tramas `@JSON*CRC` | Enlace con la placa B sin bloquear el lazo (común a ambas placas) |
| `ConsolaUSB.atender` | Texto desde Thonny | `comando()` | Probar órdenes sin teléfono (común a ambas placas) |
| `zona_muerta(v)` | −1…1 | −1…1 | Ignora valores pequeños del joystick (8 %) |
| `mezclar(x, y, limite)` | Giro y avance | Consigna de cada oruga | Conducción diferencial con ganancia de giro 0.88 |
| `MotorSuave.actualizar` | Consigna, dt | IN1, IN2, PWM | Aceleración 0.85/s, frenado 1.0/s y pausa de 50 ms al invertir el sentido |
| `EnlaceBLE` · `irq`, `poner`, `atender` | Eventos BLE | Cola de órdenes, notificaciones | Servicio FFE0/FFE1 para un solo teléfono |
| `RobotA.comando(texto)` | Orden de texto | Consignas, escobilla, operaciones | Intérprete del protocolo |
| `RobotA.latido` · `enviar_b` · `recibir_b` | Estado interno / tramas de B | Tramas H y OP | Coordinación con la placa B |
| `RobotA.controlar(ahora)` | Consignas y tiempos | TB1 | Tiempos límite del mando, mezcla y rampas |
| `RobotA.estado()` | Estado de B y motores | Líneas para la app | Telemetría cada segundo |
| `RobotA.paso` · `ejecutar` · `cerrar` | — | — | Lazo principal y apagado seguro |

**Placa B**

| Clase o función | Entrada | Salida | Propósito |
|---|---|---|---|
| `SensorColor.paso` · `elegir` · `pulso` | Salida del TCS230 | Frecuencias R, G, B y C en Hz | Ciclo de lectura no bloqueante con mediana de 3 intentos |
| `lectura_valida(lectura)` | Diccionario RGBC | `True` / `False` | Descarta lecturas incompletas o fuera de rango |
| `clasificar(lectura, refs)` | Lectura y referencias A/B | `A`, `B`, `DUDOSO`, `SIN_LUZ`, `SIN_CAL`… | Clasificación por proporciones RGB/C |
| `ConteoLatas.paso` · `nueva_lectura` · `terminar` · `reset` | Nivel del IR, lecturas | Conteos TOTAL, A, B, U | Un evento por lata con antirrebote de 60 ms |
| `RobotB.recibir_a` · `procesar_operacion` | Tramas H y OP | Orden de escobilla, calibración | Sesión, secuencia y operaciones sin repetición |
| `RobotB.actualizar_motor` | Latido y orden | STBY de TB2 | Escobilla solo con latido reciente (< 1.5 s) y sin calibración |
| `RobotB.iniciar_cal` · `nueva_lectura` | Lecturas de color | Referencia guardada en flash | Calibración por mediana de 3 lecturas |
| `RobotB.leer_calibracion` · `guardar_calibracion` | Archivo JSON | Referencias A/B | Persistencia de la calibración |
| `RobotB.estado` | Conteos y sensores | Trama S | Estado para la placa A cada 400 ms |
| `RobotB.comando_usb` | Texto desde Thonny | Prueba local | `B:1;` enciende la escobilla durante 3 s sin la placa A |

Los pines y parámetros ajustables (velocidades, rampas, tiempos y umbrales de color) están al inicio de cada archivo.

## Librerías y herramientas

| Recurso | Versión | Uso |
|---|---|---|
| MicroPython `ESP32_GENERIC_C3` | v1.29.0 | Intérprete de ambas placas |
| `machine` (`Pin`, `PWM`, `UART`, `time_pulse_us`) | Incluido | GPIO, PWM a 20 kHz, UART1 y medición de pulsos |
| `bluetooth` | Incluido | Servidor BLE (solo la placa A) |
| `json` / `ujson`, `select` / `uselect`, `sys`, `time`, `os` | Incluido | Tramas, consola USB, tiempos, sesión y archivo de calibración |
| Thonny | 4.x | Cargar `main.py` y consola |
| esptool | 4.x | Grabar MicroPython |
| Arduino Bluetooth Control (broxcode) | Android, modo BLE | Mando del operador |

No se usan librerías externas.

## Interfaz y operación

La interfaz es la app **Arduino Bluetooth Control** en modo BLE. Se conecta al dispositivo `PLAYA-C3-A`, que expone el servicio `FFE0` y la característica `FFE1`, igual que un módulo HM-10.

**Configuración (una vez).** En el mando de flechas, asignar `D:F;`, `D:B;`, `D:L;` y `D:R;`, y `S;` al soltar, con repetición mientras se mantiene presionado. Crear los botones `B:1;`, `B:0;`, `STOP;`, `CAL:A;`, `CAL:B;`, `RESET;`, `V:50;` y `V:95;`.

**Calibración (una vez por lugar de prueba).** Colocar una lata del tipo A frente al sensor de color y enviar `CAL:A;`; repetir con el tipo B y `CAL:B;`. En las pruebas se calibró con dos colores que simulan los dos tipos de lata: **gris (A)** y **rojo (B)**; las frecuencias quedaron guardadas en `calibracion_latas_v8.json` en la placa B. La app muestra `MSG:CAL_A_OK` y `MSG:CAL_B_OK`, y después `REFS:3` cuando hay dos referencias guardadas.

**Operación.**

1. Revisar que la batería esté cargada y el XL4015 en 5.0 V.
2. Colocar el robot en el suelo y encender el interruptor general.
3. Conectar la app a `PLAYA-C3-A`; esperar `LINK_B:1`.
4. Elegir la velocidad y conducir con las flechas.
5. Cerca de la lata, encender la escobilla (`B:1;`) y avanzar despacio hasta que la lata entre a la tolva.
6. Leer el conteo (`TOTAL`, `A`, `B`, `U`) y el `TIPO` en la app.
7. Apagar la escobilla (`B:0;`). Ante cualquier problema, enviar `STOP;`.
8. Al terminar, apagar el interruptor y desconectar la batería.

**Panel de la app.** El panel muestra, entre otros datos, "Última lata" (A, B o U) y "Latas recogidas" (`TOTAL`), como se ve en la [figura 28](pruebas.html#resultados-de-pruebas) y en el video 4. El video 2 documenta el mando de movimiento de la V1 desde la misma app BLE.

Pendiente: capturas de pantalla nítidas de la configuración de la app.

## Código fuente

- [Placa A · `main.py`](assets/firmware/placa_a_main.py) · [Placa B · `main.py`](assets/firmware/placa_b_main.py) · [Firmware completo (ZIP)](assets/firmware/firmware-limpia-playas.zip)

**Carga.** Grabar MicroPython (`esptool.py --baud 460800 write_flash 0 ESP32_GENERIC_C3-…-v1.29.0.bin`). Después, en Thonny, elegir *MicroPython (ESP32)*, guardar cada archivo en su placa con el nombre `main.py` y reiniciar. Las consolas muestran `ESP A / PCB V8 / INTEGRACION V8.2` y `ESP B / PCB V8 / INTEGRACION V8.2`. Desconectar la batería del robot mientras una placa está conectada por USB.
