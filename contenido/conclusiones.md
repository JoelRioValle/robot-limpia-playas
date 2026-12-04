# 6. Conclusiones

## Cumplimiento de requisitos

| ID | Requisito | Evidencia | Estado |
|---|---|---|---|
| R01 | Avanzar sobre arena | P-01 (V0 falló); V1 sin probar en arena | Pendiente |
| R02 | Levantar una lata | P-04 (lata: falló) · P-05 (papel: correcto) | No cumplido |
| R03 | Almacenar dos latas | Capacidad de la tolva | Cumplido |
| R04 | Detectar y contar cada lata | P-06: contador de 29 a 36 en la app | Cumplido en banco |
| R05 | Clasificar por color | P-06: tipos A (gris) y B (rojo) en la app, con lecturas `U` | Parcial |
| R06 | Operar por BLE con paro | P-03; paro por pérdida de mando en el firmware | Parcial |
| R07 | Autonomía ≥ 5 min | Estimación ≈ 1.3 h | Pendiente de medir |
| R08 | Caber en 50 cm | CAD 28 × 23 × 19 cm | Cumplido |

## Conclusiones

1. **Movilidad.** La prueba de la V0 mostró que el par era el factor limitante en arena (0.2 N·m frente a ≈ 1 N·m). La V1 usa un chasis de orugas con motores de 12 V. La prueba P-03 confirmó en banco el avance, retroceso y los giros desde la app; su desempeño con el peso completo sobre arena aún debe medirse.
2. **Recolección.** La rampa con escobilla sube objetos ligeros a la tolva con un solo actuador encendido/apagado (P-05), pero no levantó una lata ni con más haces de cerdas (P-02, P-04). El requisito R02 no se cumple con este mecanismo. La separación libre de 27 mm entre barras sí cumple su función: retiene objetos del tamaño de una lata (≈ 66 mm) y deja pasar las cerdas.
3. **Percepción.** El conteo con el IR y el envío del tipo de lata a la app funcionan en banco (P-06). La clasificación entre las referencias gris y roja dio A y B, pero también varias lecturas `U`, porque la prueba se hizo con los sensores en la mano y sin una distancia fija.
4. **Electrónica.** Repartir el control en dos ESP32-C3 separa la tracción (con BLE) de los sensores y la escobilla, y deja pines libres para añadir autonomía. Los adaptadores de nivel protegen las entradas de 3.3 V frente a sensores de 5 V.
5. **Software.** El firmware prioriza la seguridad: rampas de aceleración, paro al soltar el mando o perder la conexión, escobilla condicionada a un latido reciente y a que haya operador, y tramas UART con CRC y número de secuencia. La clasificación por proporciones RGB/C con calibración guardada en flash tolera cambios de intensidad de luz, pero no de color de la luz ni de orientación de la lata.

## Problemas y contratiempos por sistema

| Sistema | Problema observado | Consecuencia | Acción tomada y resultado |
|---|---|---|---|
| Movimiento mecánico | El prototipo V0 tenía aproximadamente 0.2 N·m de par frente a ≈ 1 N·m estimado para moverse en arena. | Las orugas giraban, pero el robot no avanzaba sin ayuda. | Se sustituyó por el chasis V1 con motores de 12 V. La prueba P-03 confirmó el control de ambas orugas, sus sentidos y los giros en banco. |
| Control desde el teléfono | El primer programa produjo `AttributeError: 'Orugas' object has no attribute 'bt'`; después, la app inicial detectaba `ORUGAS` pero no podía conectarse porque utilizaba Bluetooth clásico y el ESP32-C3 estaba programado con BLE. | No era posible mandar el robot desde el teléfono. | Se corrigió la inicialización del programa y se cambió a **Arduino Bluetooth Control de BroxCode** en modo BLE. La conducción quedó operativa, como muestra el video de P-03. |
| Recolección | Los primeros haces de cerdas no tuvieron agarre suficiente. Agregar más cerdas tampoco permitió levantar una lata de aluminio. | La lata no subió por la rampa ni llegó a la tolva. | Se verificó el mecanismo con papel arrugado: sí sube objetos ligeros, pero el requisito de recoger latas no queda demostrado con la escobilla actual. |
| Sensores y clasificación | El TCS230 se probó sostenido con la mano, sin distancia ni iluminación constantes. | La app mostró correctamente tipos A y B, pero también varias lecturas `U` (desconocido). | Se guardaron referencias de calibración y se confirmó el conteo con el IR; para repetir la prueba se debe fijar la posición del sensor respecto a la lata. |
| Comunicación entre placas | Durante la prueba A–B, la consola del ESP A mostró caracteres ilegibles y `SyntaxError` al recibir datos, por lo que no se podía distinguir si el problema provenía del enlace UART o de la entrada interpretada por Thonny. | Se detuvo temporalmente la integración completa de tracción, sensores y app. | Se aisló el subsistema y se conectó el ESP B directamente al teléfono. Así se comprobó que el conteo y el envío del tipo de lata sí funcionan por separado. |
| Integración | El movimiento, la recolección ligera y el sensado se validaron en ensayos separados. | Aún no existe una prueba continua que demuestre conducir, recoger una lata, contarla y clasificarla en una sola operación. | Las pruebas por bloques permitieron localizar cada problema sin atribuirlo al sistema completo; los resultados individuales quedan documentados en P-03, P-05 y P-06. |

## Limitaciones y trabajo futuro

- **Captura de latas.** Posibles mejoras, por probar: cerdas más rígidas o paletas de hule en lugar de haces sueltos, menor inclinación de la rampa (por ejemplo 25°) y un motor de escobilla con más par. Conviene medir la fuerza que necesita una lata para subir la rampa.
- **Clasificación.** Fijar el TCS230 a distancia constante de la lata y protegerlo de la luz exterior; después medir el acierto con 10 lecturas por tipo.
- El robot no es autónomo; para competir en el TMR falta la lógica de navegación, la detección del borde arena/lona y un mecanismo de descarga hacia los depósitos.
- La clasificación por color mira la lata desde arriba, mientras la franja amarilla está en el 25 % inferior; según la orientación de la lata puede no ser visible.
- Si el motorreductor amarillo fuera la versión común de 3–6 V, alimentado con VBAT trabajaría sobrevoltado; en ese caso conviene conectar PWMA de TB2 a un GPIO y limitar el ciclo útil al 50 %.
- Faltan fusible en VBAT y monitoreo de voltaje de la batería.
- Las PCB diseñadas en KiCad no se fabricaron; generar Gerber y ajustar la alimentación de TB2 (en el diseño V8 venía de un convertidor de 6 V, en el robot sale de la batería).

## Índice de evidencias

| Evidencia | Archivo | Criterios |
|---|---|---|
| Bocetos | [bocetos-originales.jpg](assets/bocetos-originales.jpg) | B02 |
| CAD de piezas (STEP/STL) | [Diseño mecánico](mecanica.html#piezas-disenadas) | B05, B07 |
| Ensamble CAD | [Robot_recolector_ensamble_v1.step](assets/Robot_recolector_ensamble_v1.step) | B05, B07 |
| BOM mecánica y electrónica | [bom_mecanica.csv](assets/bom_mecanica.csv) · [bom_electronica.csv](assets/bom_electronica.csv) | B06, B14 |
| Fotografías de armado | [Fabricación](fabricacion.html#evidencia-del-ensamble) | B10, B11 |
| Diagramas eléctricos | [Electrónica](electronica.html) · [conexiones.csv](assets/conexiones.csv) | B13, B15 |
| Proyectos KiCad | [Tracción](assets/electronica/Traccion_C3_V8.zip) · [Recolección](assets/electronica/Recoleccion_C3_V8.zip) | B16 |
| Planos de fabricación | [planos-robot-limpia-playas.pdf](assets/planos/planos-robot-limpia-playas.pdf) | B08 |
| Firmware | [Placa A](assets/firmware/placa_a_main.py) · [Placa B](assets/firmware/placa_b_main.py) | B19–B24 |
| Video prueba en arena V0 | [v0-prueba-arena.mp4](assets/evidencias/v0-prueba-arena.mp4) | B12, B29 |
| Video control de movimiento V1 | [v1-control-movimiento.mp4](assets/evidencias/v1-control-movimiento.mp4) | B12, B21, B27 |
| Video recolección de papel | [v1-recoleccion-papel.mp4](assets/evidencias/v1-recoleccion-papel.mp4) | B12, B27 |
| Video conteo y clasificación | [v1-sensado-latas.mp4](assets/evidencias/v1-sensado-latas.mp4) | B18, B26, B27 |
| Reporte de integración | [PDF](assets/evidencias/Integracion_y_Pruebas_Robot_Limpiaplayas.pdf) | B12, B25–B29 |
| Resultados de pruebas | [resultados_pruebas.csv](assets/resultados_pruebas.csv) | B12, B26–B28 |

## Pendientes para la entrega final

- [ ] Registrar las pruebas E-01 a E-08, en especial la corriente de los motores (la bandera `TRACCION_VALIDADA` ya está en `True`).
- [ ] Medir el acierto de clasificación con los sensores fijos en el robot (10 lecturas por tipo).
- [ ] Probar una mejora de la escobilla para levantar latas.
- [ ] Prueba de movilidad en arena y prueba funcional completa en video.
- [ ] Capturas de la app configurada.
- [ ] Planos acotados en PDF y parámetros de impresión.
- [ ] Foto final de la integración con batería y elementos señalados.
