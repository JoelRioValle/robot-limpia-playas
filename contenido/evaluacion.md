# Autoevaluación

<p class="lead">Estado de la evidencia frente a los 31 criterios de la <a href="https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html">rúbrica resumida</a>. Un criterio se marca <em>Cumple</em> solo si toda su evidencia está publicada y corresponde a la versión física presentada.</p>

| Estado | Criterios | Peso |
|---|---:|---:|
| <span class="estado cumple">Cumple</span> | 11 | 36 |
| <span class="estado parcial">Parcial</span> | 19 | 61 |
| <span class="estado pendiente">Pendiente</span> | 1 | 3 |
| **Total** | **31** | **100** |

Puntaje acreditable con la evidencia actual (solo criterios que cumplen): **36 / 100**.

[Descargar matriz en CSV](assets/matriz_evaluacion.csv)

## 1. Concepto y definición

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B01 | Problema, objetivos y requisitos | 3 | <span class="estado cumple">Cumple</span> | [Problema, objetivos, alcance y tabla de requisitos con método de verificación.](concepto.html#requisitos-y-restricciones) | — |
| B02 | Bocetos de la solución | 3 | <span class="estado cumple">Cumple</span> | [Lámina de bocetos con vistas lateral, superior y perspectiva.](concepto.html#bocetos) | — |
| B03 | Alternativas y selección | 3 | <span class="estado cumple">Cumple</span> | [Comparación ruedas + garra frente a orugas + rampa con escobilla y justificación.](concepto.html#alternativas-y-seleccion) | — |
| B04 | Arquitectura general | 3 | <span class="estado cumple">Cumple</span> | [Diagrama de subsistemas y tabla de interfaces.](concepto.html#arquitectura-general) | — |

## 2. Mecánica y fabricación

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B05 | Arquitectura y dimensiones mecánicas | 3 | <span class="estado parcial">Parcial</span> | [Dimensiones medidas de cada pieza (CAD y planos), geometría de la rampa, chasis y accionamiento.](mecanica.html#configuracion-general) | Detalle de uniones y del acople motor-eje en el robot. |
| B06 | Lista de materiales mecánicos | 4 | <span class="estado parcial">Parcial</span> | [BOM con piezas, cantidades, material y dimensiones.](mecanica.html#lista-de-materiales-mecanicos) | Proveedor y costo. |
| B07 | Archivos editables y de fabricación | 4 | <span class="estado parcial">Parcial</span> | [STEP y STL de cuatro piezas y del ensamble; planos generados desde los STEP.](mecanica.html#piezas-disenadas) | Archivo CAD nativo de cada pieza. |
| B08 | Planos de fabricación | 4 | <span class="estado cumple">Cumple</span> | [Cinco planos acotados (ensamble y 4 piezas) con vistas, detalles, material, escala y tolerancias.](mecanica.html#planos-de-fabricacion) | — |
| B09 | Registro de fabricación por versión | 3 | <span class="estado parcial">Parcial</span> | [Proceso y material por pieza; foto de las piezas impresas.](fabricacion.html#registro-de-fabricacion) | Impresora, parámetros, tiempos y ajustes. |
| B10 | Secuencia de construcción y ensamblaje | 3 | <span class="estado parcial">Parcial</span> | [Secuencia de montaje en seis pasos con fotografías de las piezas y del armado.](fabricacion.html#secuencia-de-ensamblaje) | Fotografía de cada paso. |
| B11 | Evidencia de las versiones ensambladas | 4 | <span class="estado parcial">Parcial</span> | [Fotografías del robot ensamblado, del chasis y del mecanismo.](fabricacion.html#evidencia-del-ensamble) | Foto final con batería y elementos señalados. |
| B12 | Pruebas mecánicas | 3 | <span class="estado parcial">Parcial</span> | [Seis ensayos registrados; videos de movilidad V0, control de orugas V1, recolección ligera y sensado, con sus ajustes.](pruebas.html#resultados-de-pruebas) | Prueba de movilidad en arena con la V1. |

## 3. Electrónica

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B13 | Diagrama de bloques electrónico | 3 | <span class="estado cumple">Cumple</span> | [Diagrama de bloques con alimentación, control, entradas y salidas.](electronica.html#diagrama-de-bloques) | — |
| B14 | Lista de materiales electrónicos | 3 | <span class="estado parcial">Parcial</span> | [BOM con número de parte, cantidad y especificación.](electronica.html#lista-de-materiales-electronicos) | Referencias de compra de cada componente. |
| B15 | Esquemático completo y editable | 4 | <span class="estado parcial">Parcial</span> | [Diagramas de conexión del circuito instalado (generados de un CSV) y esquemático KiCad V8.](electronica.html#conexiones-de-la-placa-a) | Actualizar en KiCad la alimentación de TB2 desde la batería. |
| B16 | Diseño de tarjeta y archivos de fabricación | 4 | <span class="estado parcial">Parcial</span> | [Proyectos KiCad de las dos tarjetas con vistas de PCB.](electronica.html#tarjetas) | Archivos Gerber y de perforación. |
| B17 | Manufactura y montaje electrónico | 3 | <span class="estado parcial">Parcial</span> | [Fotografías de las tarjetas perforadas Steren y pruebas de banco.](electronica.html#tarjetas) | Foto de la tarjeta B terminada y correcciones hechas. |
| B18 | Pruebas electrónicas por bloques | 3 | <span class="estado parcial">Parcial</span> | [Protocolo por bloques; sensores IR y color probados en banco y mostrados en la app (video 4).](electronica.html#pruebas-por-bloques) | Mediciones de voltaje y corriente registradas. |

## 4. Programación e interfaz

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B19 | Arquitectura del software | 3 | <span class="estado cumple">Cumple</span> | [Diagrama de módulos de ambas placas, protocolo de órdenes y tramas UART.](software.html#arquitectura) | — |
| B20 | Diagrama de flujo | 3 | <span class="estado cumple">Cumple</span> | [Diagramas de flujo de los lazos de la placa A y de la placa B.](software.html#diagramas-de-flujo) | — |
| B21 | Interfaz y procedimiento de operación | 3 | <span class="estado parcial">Parcial</span> | [Configuración, calibración y procedimiento de operación; control de orugas y panel de conteo mostrados en video.](software.html#interfaz-y-operacion) | Capturas nítidas de la configuración de la app. |
| B22 | Librerías y dependencias | 3 | <span class="estado cumple">Cumple</span> | [Tabla de herramientas, módulos y versiones.](software.html#librerias-y-herramientas) | — |
| B23 | Organización en funciones | 4 | <span class="estado cumple">Cumple</span> | [Tablas de clases y funciones de ambas placas con entrada, salida y propósito.](software.html#organizacion-en-funciones) | — |
| B24 | Código fuente final descargable | 4 | <span class="estado cumple">Cumple</span> | [Código MicroPython de ambas placas, descargable, con versiones e instrucciones de carga.](software.html#codigo-fuente) | — |

## 5. Integración y pruebas

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B25 | Integración física de subsistemas | 3 | <span class="estado parcial">Parcial</span> | [Fotografías del cableado en la tolva y del montaje.](pruebas.html#integracion-fisica) | Foto con batería, placas y drivers instalados. |
| B26 | Integración entre electrónica y software | 3 | <span class="estado parcial">Parcial</span> | [Tracción desde la app, conteo, clasificación y calibración verificados en banco con video.](pruebas.html#integracion-electronica-y-software) | Escobilla accionada desde la app en el robot. |
| B27 | Pruebas de los modos de operación | 4 | <span class="estado parcial">Parcial</span> | [Videos de conducción desde la app, recolección de papel y conteo/clasificación en banco.](pruebas.html#modos-de-operacion) | Video de la escobilla accionada desde la app y del paro total. |
| B28 | Prueba funcional completa | 3 | <span class="estado pendiente">Pendiente</span> | [Protocolo definido; no se pudo hacer con latas porque la escobilla no las levanta.](pruebas.html#prueba-funcional-completa) | Prueba completa en un video continuo. |
| B29 | Comparación de las versiones fabricadas | 3 | <span class="estado parcial">Parcial</span> | [Comparación V0 y V1 con fotografías y video de la prueba de la V0.](pruebas.html#comparacion-de-versiones) | Medir la V1 en la misma arena. |

## 6. Conclusiones y entrega

| ID | Criterio | Peso | Estado | Evidencia | Falta |
|---|---|---:|---|---|---|
| B30 | Conclusiones técnicas | 2 | <span class="estado parcial">Parcial</span> | [Conclusiones con requisitos, problemas y limitaciones.](conclusiones.html#conclusiones) | Actualizar con las pruebas finales. |
| B31 | Evidencias coherentes con la entrega | 2 | <span class="estado parcial">Parcial</span> | [Índice de evidencias con planos, código, video y fotografías.](conclusiones.html#indice-de-evidencias) | Video de la prueba completa con la V1. |
