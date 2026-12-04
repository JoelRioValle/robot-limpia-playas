# Robot limpia playas

Robot teleoperado sobre orugas que recoge latas de la arena con una rampa de barras y una escobilla giratoria, las almacena en una tolva y clasifica su color. Proyecto de Integración Mecatrónica, Universidad Iberoamericana (2026).

**Documentación:** https://joelriovalle.github.io/robot-limpia-playas/

![Robot ensamblado](evidencias/fotos-reporte/ensamble-en-laboratorio.jpg)

| | |
|---|---|
| Equipo | Emilio Acuña, Joel Rio Valle Ortiz y Alonso Cruz |
| Docentes | Huber Giron y Janet Lopez |
| Control | 2 × ESP32-C3 SuperMini (MicroPython), enlace UART |
| Mando | App *Arduino Bluetooth Control* por BLE |
| Potencia | 2 × TB6612FNG, LiPo 3S 3300 mAh, XL4015 a 5 V |
| Sensores | IR E18-D80NK, color TCS230 |

## Organización del repositorio

| Carpeta | Contenido |
|---|---|
| `contenido/` | Texto del reporte en Markdown (una página por sección) |
| `datos/` | Criterios de evaluación, BOM, conexiones (pines) y resultados de pruebas |
| `cad/` | Ensamble STEP, piezas STEP/STL, vistas, inspección dimensional y planos (PDF) |
| `electronica/` | Proyectos KiCad, diagrama V8 y hojas de datos |
| `firmware/` | Código MicroPython de la placa A y la placa B |
| `evidencias/` | Fotografías y reporte de integración |
| `scripts/` | Generación del sitio y de los diagramas |
| `docs/` | Sitio generado que publica GitHub Pages (no editar a mano) |

## Actualizar el sitio

```bash
python -m pip install -r requirements-docs.txt
python scripts/build_docs.py     # genera docs/ y los diagramas
python scripts/check_links.py    # verifica enlaces internos
python scripts/draw_planos.py     # planos desde los STEP (requiere cadquery y playwright)
python -m http.server 8000 --directory docs   # vista local en http://localhost:8000
```

- Para cambiar un pin, editar `datos/conexiones.csv` **y** las constantes al inicio de `firmware/placa_*/main.py`; los diagramas se regeneran solos.
- Para cambiar el estado de un criterio, editar `datos/criterios.json`.
- GitHub Pages publica desde la rama `main`, carpeta `/docs`.

## Licencia y uso de IA

Documentación y diagramas organizados con apoyo de IA; el diseño, la fabricación y las evidencias son del equipo. Three.js se incluye bajo licencia MIT (`docs/assets/vendor/LICENSE-three.txt`).
