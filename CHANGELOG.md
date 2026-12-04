# Cambios

## 2026-12-04 · Video de movimiento y contratiempos

- Video P-03 del control de las dos orugas desde la app BLE.
- Problemas y soluciones documentados por sistema: movimiento, app, recolección, sensores, UART e integración.
- Evidencia de P-03 y conclusiones actualizadas sin presentar la prueba elevada como validación sobre arena.

## 2026-12-04 · Pruebas de recolección y sensado

- P-04 corregida: la escobilla no levanta la lata. Nueva P-05: el mecanismo sube papel arrugado (video).
- Nueva P-06: conteo con IR y clasificación gris (A) / rojo (B) mostrados en la app (video y cuadros del panel).
- Requisitos, conclusiones y autoevaluación actualizados con estos resultados.

## 2026-12-04 · Planos, código de la placa B y video V0

- Planos acotados (ensamble y 4 piezas) generados desde los STEP con `scripts/draw_planos.py`; PDF en `cad/planos/`.
- Código de la placa B (sensores, escobilla, conteo y calibración) y versión actual de la placa A.
- Diagrama de flujo de la placa B; tablas de funciones y protocolo UART completos.
- Video de la prueba en arena de la V0, foto de piezas listas para ensamblar y medidas reales de la rampa (barra 8, separación 27).

## 2026-12-03 · Código real de la placa A

- Se reemplazó el firmware de ejemplo por el código del equipo (placa A, integración V8.2) y se documentó su protocolo.
- Controlador confirmado: ESP32-C3 SuperMini; pines restaurados a los del diagrama V8.
- Tarjetas perforadas Steren como montaje real; PCB KiCad como diseño no fabricado.

## 2026-12-03 · Reestructuración

- Navegación por las seis secciones de la rúbrica; texto reescrito en formato de reporte.
- Diagramas de bloques, alimentación, conexiones y adaptación de niveles.
- Autoevaluación con estado Cumple / Parcial / Pendiente por criterio.
- Archivos reorganizados en `cad/`, `electronica/` y `evidencias/`; se eliminaron duplicados.

## 2026-12-02

Piezas STEP/STL, fotografías del prototipo, reporte de integración y diseños KiCad.

## 2026-11-27

Base documental, ensamble CAD, visor 3D y matriz de criterios.
