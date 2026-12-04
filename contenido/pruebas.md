# 5. Integración y pruebas

## Integración física

<div class="gallery">
<figure><img src="assets/evidencias/cableado-en-tolva.jpg" alt="Cableado instalado dentro de la tolva"><figcaption>Figura 26. Cableado de motores y sensores dentro de la tolva.</figcaption></figure>
<figure><img src="assets/evidencias/montaje-compartimento.jpeg" alt="Carrocería sobre las orugas con cables y motorreductor de la escobilla"><figcaption>Figura 27. Carrocería montada; cables de motores hacia la tolva.</figcaption></figure>
</div>

El cableado de motores y sensores se concentra en la tolva (figura 26). Los cables de potencia (VBAT y retornos de motor) se tienden separados de los de señal, como indica la [sección 3](electronica.html#alimentacion).

Pendiente: fotografía final con batería, placas y drivers instalados y señalados.

## Resultados de pruebas

| ID | Fecha | Prueba | Condición | Resultado | Acción |
|---|---|---|---|---|---|
| P-01 | 21/10/2026 | Desplazamiento (V0) | Arena exterior | **Falló:** no avanzó. Par del motor 0.2 N·m frente a ≈ 1 N·m estimado como necesario | Cambio a chasis de orugas con motores de 12 V (V1) |
| P-02 | 01/12/2026 | Captura de lata | Mesa, 1 lata | **Falló:** las cerdas no tuvieron agarre suficiente | Se añadieron más haces de cerdas |
| P-03 | 01/12/2026 | Control de orugas desde la app | Banco, robot elevado | **Correcto:** avance, retroceso y giros responden a las órdenes BLE | Se verificaron ambos sentidos y la conducción diferencial |
| P-04 | 02/12/2026 | Captura de lata con cerdas corregidas | Mesa, 1 lata | **Falló:** la escobilla no logró subir la lata a la tolva | Se probó con un objeto ligero (P-05) |
| P-05 | 04/12/2026 | Captura de papel arrugado | Mesa, escobilla girando | **Correcto:** el papel sube por la rampa y cae en la tolva | El mecanismo funciona con objetos ligeros |
| P-06 | 04/12/2026 | Conteo y clasificación en banco | Sensores en la mano; referencias gris (A) y roja (B) | **Parcial:** el contador subió de 29 a 36 con cada paso frente al IR; la app mostró A, B y varias veces U | Fijar la posición de los sensores y medir el acierto |

<figure class="diagram"><video controls preload="metadata" poster="assets/evidencias/v0-atascado-arena.jpg" style="width:100%;border-radius:8px"><source src="assets/evidencias/v0-prueba-arena.mp4" type="video/mp4"></video><figcaption>Video 1. P-01: el prototipo V0 en arena seca. Las orugas giran pero el robot no avanza sin ayuda; se concluyó que los motores no tenían par suficiente (17 s).</figcaption></figure>

<figure class="diagram"><video controls preload="metadata" poster="assets/evidencias/v1-control-movimiento.jpg" style="width:100%;max-height:520px;border-radius:8px;background:#000"><source src="assets/evidencias/v1-control-movimiento.mp4" type="video/mp4"></video><figcaption>Video 2. P-03: prueba de banco del sistema de movimiento V1. Desde la app BLE se accionan las dos orugas para comprobar avance, retroceso y giros (40 s). El robot está elevado; esta evidencia valida el control, los sentidos y el driver, no la tracción sobre arena.</figcaption></figure>

<figure class="diagram"><video controls preload="metadata" poster="assets/evidencias/v1-recoleccion-papel.jpg" style="width:100%;max-height:520px;border-radius:8px;background:#000"><source src="assets/evidencias/v1-recoleccion-papel.mp4" type="video/mp4"></video><figcaption>Video 3. P-05: la escobilla sube papel arrugado por la rampa hasta la tolva (prueba de banco, 3 s).</figcaption></figure>

<figure class="diagram"><video controls preload="metadata" poster="assets/evidencias/v1-sensado-latas.jpg" style="width:100%;border-radius:8px;background:#000"><source src="assets/evidencias/v1-sensado-latas.mp4" type="video/mp4"></video><figcaption>Video 4. P-06: sensado en banco. Al pasar un objeto frente al sensor IR, el contador de la app aumenta y "Última lata" muestra el tipo clasificado (17 s).</figcaption></figure>

<figure class="cover"><img src="assets/evidencias/app-panel-conteo.jpg" alt="Tres cuadros del panel de la app: Última lata A con 31 latas, B con 34 y A con 36"><figcaption>Figura 28. Panel de la app durante P-06: "Última lata" y "Latas recogidas" (A con 31, B con 34, A con 36).</figcaption></figure>

[Descargar resultados (CSV)](assets/resultados_pruebas.csv) · [Reporte de integración (PDF)](assets/evidencias/Integracion_y_Pruebas_Robot_Limpiaplayas.pdf)

<div class="gallery">
<figure><img src="assets/evidencias/prueba-control-orugas.jpg" alt="Control de las orugas desde la app del teléfono en banco"><figcaption>Figura 29. P-03: control de orugas desde el teléfono.</figcaption></figure>
<figure><img src="assets/evidencias/prueba-recoleccion-lata.jpg" alt="Lata sobre la rampa durante la prueba de captura"><figcaption>Figura 30. P-04: intento de captura de lata.</figcaption></figure>
</div>

## Integración electrónica y software

| Orden | Entrada | Salida eléctrica | Acción esperada | Estado |
|---|---|---|---|---|
| `D:F;` / `D:B;` | App → BLE → A | AIN/BIN y PWM en TB1 | Avance / retroceso | Verificado en banco (P-03) |
| `D:L;` / `D:R;` | App → BLE → A | Canales en sentidos opuestos | Giro sobre su eje | Verificado en banco (P-03) |
| `B:1;` / `B:0;` | App → A → latido UART → B | STBY de TB2 | Escobilla gira / se detiene | Pendiente |
| Objeto frente al IR | E18 → divisor → B → A | `TOTAL` + 1 | "Latas recogidas" en la app | Verificado en banco (P-06) |
| Objeto frente al TCS230 | TCS230 → Q1 → B → A | `ULT`: `A`, `B` o `U` | "Última lata" en la app | Verificado en banco, con varias lecturas `U` (P-06) |
| `CAL:A;` / `CAL:B;` | App → A → OP → B | Referencias en `calibracion_latas_v8.json` | Gris = A, rojo = B | Verificado (referencias guardadas) |
| Mando soltado o desconexión BLE | Tiempo límite / evento BLE en A | STBY bajo en TB1; latido `b=0` | Paro | Pendiente |

## Modos de operación

El robot tiene un único modo de control, **teleoperado por BLE**, con tres funciones que se activan desde la app:

| Función | Acceso | Evidencia |
|---|---|---|
| Conducción (8 direcciones, velocidad 0–100 %) | Flechas `D:…;` y botones `V:…;` | Prueba de banco P-03 (figura 29 y video 2) |
| Recolección (escobilla) | Botones `B:1;` / `B:0;` | Video 2 (P-05, con papel) |
| Calibración de color y conteo | Botones `CAL:A;`, `CAL:B;`, `RESET;` | Video 3 (P-06) |
| Paro total | Botón `STOP;` o desconexión | Pendiente |

## Prueba funcional completa

**Estado.** No se ha podido realizar con latas porque la escobilla todavía no las levanta (P-04). Con el mecanismo actual se demostró por separado la recolección de un objeto ligero (P-05) y el conteo y la clasificación (P-06).

Protocolo: en una superficie de arena de 2 × 1 m, colocar dos latas (una de cada tipo) a 1 m del robot. Con un solo video continuo: conducir hasta la primera lata, encender la escobilla, capturarla, leer su color en la app; repetir con la segunda y recorrer 1 m con giros. Registrar tiempo total, latas capturadas, latas retenidas, clasificación mostrada y atascos.

| Métrica | Fórmula | Resultado |
|---|---|---|
| Eficiencia de captura | latas en tolva / latas colocadas | Pendiente |
| Retención | latas al final / latas capturadas | Pendiente |
| Acierto de color | lecturas correctas / lecturas | Pendiente |
| Velocidad media en arena | distancia / tiempo | Pendiente |

## Comparación de versiones

| Criterio | V0 · prototipo de movilidad | V1 · versión entregada |
|---|---|---|
| Estructura | Chasis de orugas pequeño con carcasa roja | Chasis de orugas de aluminio + piezas PLA |
| Motores de tracción | 0.2 N·m | 12 V, 170–350 rpm |
| Recolección | No incluida | Rampa de 6 barras + escobilla |
| Electrónica | Protoboard | Tarjetas perforadas Steren, ESP32-C3 |
| Movilidad | No avanzó en arena (P-01) | Control y sentidos verificados en banco (P-03); arena pendiente de medir |
| Captura de objetos | — | Lata: no (P-04) · papel: sí (P-05) |

<div class="gallery">
<figure><img src="assets/evidencias/v0-prototipo-arena.jpg" alt="Prototipo V0 con carcasa roja sobre orugas pequeñas"><figcaption>Figura 31. V0 · prototipo de movilidad.</figcaption></figure>
<figure><img src="assets/evidencias/ensamble-en-laboratorio.jpg" alt="Versión V1 con carrocería blanca, rampa y escobilla"><figcaption>Figura 32. V1 · versión entregada.</figcaption></figure>
</div>

La V1 corrige la falta de par de la V0. La comparación quedará completa al medir la V1 en la misma arena que la V0.
