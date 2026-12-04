# Robot limpia playas

<p class="lead">Robot teleoperado sobre orugas que recoge latas de la arena con una rampa de barras y una escobilla giratoria, las almacena en una tolva interior e identifica su color. Se controla desde un teléfono por Bluetooth Low Energy.</p>

<div class="hero-actions"><a class="button" href="concepto.html">Leer el reporte</a><a class="button secondary" href="evaluacion.html">Autoevaluación (31 criterios)</a></div>

<figure class="cover"><img src="assets/evidencias/ensamble-en-laboratorio.jpg" alt="Robot ensamblado: orugas, carrocería blanca de PLA, rampa de barras negras y eje con cerdas"><figcaption>Figura 1. Prototipo ensamblado en el laboratorio (versión V1).</figcaption></figure>

## Resumen

El proyecto toma como escenario de referencia la categoría *Robots Limpiadores de Playa* del Torneo Mexicano de Robótica 2026: una isla de arena con latas de 355 ml pintadas de negro (inorgánicas) o negro con franja amarilla (orgánicas). El robot avanza con un chasis de orugas, sube objetos con una escobilla que gira sobre una rampa de seis barras y los guarda en una tolva con capacidad para dos latas. Un sensor infrarrojo detecta cada objeto para contarlo y un sensor de color calibrado lo clasifica; la app muestra el total y el tipo del último. En las pruebas el mecanismo subió papel pero todavía no una lata.

El control se reparte entre dos ESP32-C3 SuperMini: la **placa A** recibe las órdenes de la app *Arduino Bluetooth Control* y mueve las orugas; la **placa B** acciona la escobilla y lee los sensores. Ambas se comunican por UART.

<div class="kpi"><div><strong>28 × 23 × 19 cm</strong><span>Envolvente CAD (límite TMR: 50 cm)</span></div><div><strong>2 latas</strong><span>Capacidad de la tolva</span></div><div><strong>LiPo 3S</strong><span>11.1 V · 3300 mAh</span></div><div><strong>BLE 5.0</strong><span>Mando desde el teléfono</span></div></div>

## Ficha técnica

| Subsistema | Solución |
|---|---|
| Estructura | Carrocería, base, rampa y eje impresos en PLA sobre chasis comercial de aluminio de 2 mm |
| Movilidad | Dos orugas, cada una con motorreductor 33GB-520 de 12 V (170–350 rpm en vacío) |
| Recolección | Rampa de 6 barras a 35° y eje de 200 mm con haces de cerdas, accionado por un motorreductor TT |
| Almacenamiento | Tolva interior para dos latas, con sensor de color TCS230 encima |
| Percepción | Sensor IR E18-D80NK (3–80 cm) y sensor de color TCS230 |
| Control | 2 × ESP32-C3 SuperMini con MicroPython; enlace UART entre placas |
| Potencia | 2 × TB6612FNG; batería LiPo 3S; reductor XL4015 a 5 V |
| Operación | Teleoperada desde *Arduino Bluetooth Control* (Android, modo BLE) |

## Estructura del reporte

<div class="chapter-grid">
<a href="concepto.html"><span>1. Concepto y arquitectura</span><p>Problema, objetivos, requisitos, bocetos, alternativas y subsistemas.</p></a>
<a href="mecanica.html"><span>2. Diseño mecánico</span><p>Dimensiones, mecanismo de recolección, piezas CAD, modelo 3D y BOM.</p></a>
<a href="fabricacion.html"><span>2.1 Fabricación y ensamblaje</span><p>Registro de fabricación, secuencia de montaje y fotografías.</p></a>
<a href="electronica.html"><span>3. Electrónica</span><p>Diagrama de bloques, alimentación, conexiones de cada placa y adaptación de señales.</p></a>
<a href="software.html"><span>4. Programación e interfaz</span><p>Arquitectura, flujo, comandos, funciones y código descargable.</p></a>
<a href="pruebas.html"><span>5. Integración y pruebas</span><p>Montaje integrado, resultados, modos de operación y versiones.</p></a>
<a href="conclusiones.html"><span>6. Conclusiones</span><p>Cumplimiento de requisitos, limitaciones e índice de evidencias.</p></a>
<a href="evaluacion.html"><span>Autoevaluación</span><p>Estado de cada criterio de la rúbrica con su evidencia.</p></a>
</div>

## Equipo

| | |
|---|---|
| Integrantes | Emilio Acuña, Joel Rio Valle Ortiz y Alonso Cruz |
| Institución | Universidad Iberoamericana |
| Asignatura | Integración Mecatrónica |
| Docentes | Huber Giron y Janet Lopez |
| Entrega | Diciembre de 2026 |

## Referencias

1. Federación Mexicana de Robótica. *Reglamento TMR 2026 · Robots Limpiadores de Playa*. [PDF](assets/reglamento-tmr-2026.pdf).
2. H. Giron. *Autoevaluación resumida · Proyecto de Integración Mecatrónica*. [Rúbrica](https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html).
3. H. Giron y A. López-González. *Documentación CNC* (repositorio de ejemplo). [Sitio](https://hubergiron.github.io/cnc/).
