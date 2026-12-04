"""Genera el sitio estático (docs/) a partir de contenido/*.md y datos/."""
from pathlib import Path
from html.parser import HTMLParser
import csv, html, json, shutil, zipfile
import markdown
from render_pcb_previews import render_previews
import draw_diagrams

ROOT = Path(__file__).resolve().parents[1]
DOCS, ASSETS = ROOT / 'docs', ROOT / 'docs/assets'
esc = html.escape
pages = json.loads((ROOT / 'datos/navegacion.json').read_text(encoding='utf-8'))
criteria = json.loads((ROOT / 'datos/criterios.json').read_text(encoding='utf-8'))
assert len(criteria) == 31 and len({c['id'] for c in criteria}) == 31
TOTAL = sum(c['peso'] for c in criteria)
CLASS = {'Cumple': 'cumple', 'Parcial': 'parcial', 'Pendiente': 'pendiente'}
UPDATED = '4 de diciembre de 2026'


def badge(estado):
    return f'<span class="estado {CLASS[estado]}">{esc(estado)}</span>'


# ---------------------------------------------------------------- matriz
def build_matrix():
    groups = [('1. Concepto y definición', 1, 4), ('2. Mecánica y fabricación', 5, 12), ('3. Electrónica', 13, 18),
              ('4. Programación e interfaz', 19, 24), ('5. Integración y pruebas', 25, 29), ('6. Conclusiones y entrega', 30, 31)]
    pts = {k: sum(c['peso'] for c in criteria if c['estado'] == k) for k in CLASS}
    n = {k: sum(1 for c in criteria if c['estado'] == k) for k in CLASS}
    md = ['# Autoevaluación', '',
          '<p class="lead">Estado de la evidencia frente a los 31 criterios de la '
          '<a href="https://hubergiron.github.io/Integracion-mecatronica/evaluacion-resumida.html">rúbrica resumida</a>. '
          'Un criterio se marca <em>Cumple</em> solo si toda su evidencia está publicada y corresponde a la versión física presentada.</p>', '',
          '| Estado | Criterios | Peso |', '|---|---:|---:|']
    for k in CLASS:
        md.append(f'| {badge(k)} | {n[k]} | {pts[k]} |')
    md += [f'| **Total** | **31** | **{TOTAL}** |', '',
           f'Puntaje acreditable con la evidencia actual (solo criterios que cumplen): **{pts["Cumple"]} / {TOTAL}**.', '',
           '[Descargar matriz en CSV](assets/matriz_evaluacion.csv)', '']
    for title, a, b in groups:
        md += [f'## {title}', '', '| ID | Criterio | Peso | Estado | Evidencia | Falta |', '|---|---|---:|---|---|---|']
        for c in criteria[a - 1:b]:
            ev = f"[{c['evidencia'] or 'Ver sección'}]({c['enlace']})" if c['enlace'] else c['evidencia']
            md.append(f"| {c['id']} | {c['criterio']} | {c['peso']} | {badge(c['estado'])} | {ev} | {c['falta'] or '—'} |")
        md.append('')
    (ROOT / 'contenido/evaluacion.md').write_text('\n'.join(md), encoding='utf-8')
    with (ROOT / 'datos/matriz_evaluacion.csv').open('w', newline='', encoding='utf-8-sig') as f:
        w = csv.DictWriter(f, fieldnames=criteria[0].keys(), lineterminator='\n')
        w.writeheader()
        w.writerows(criteria)


# ---------------------------------------------------------------- recursos
def copy_assets():
    for sub in ('evidencias', 'firmware', 'electronica', 'piezas'):
        shutil.rmtree(ASSETS / sub, ignore_errors=True)
        (ASSETS / sub).mkdir(parents=True)
    pairs = [('cad/original/Robot_recolector_ensamble_v1.step', 'Robot_recolector_ensamble_v1.step'),
             ('cad/derivados/modelo.json', 'modelo.json'), ('cad/derivados/inspeccion.json', 'inspeccion.json'),
             ('datos/matriz_evaluacion.csv', 'matriz_evaluacion.csv'), ('datos/bom_mecanica.csv', 'bom_mecanica.csv'),
             ('datos/bom_electronica.csv', 'bom_electronica.csv'), ('datos/conexiones.csv', 'conexiones.csv'),
             ('datos/resultados_pruebas.csv', 'resultados_pruebas.csv'),
             ('evidencias/Integracion_y_Pruebas_Robot_Limpiaplayas.pdf', 'evidencias/Integracion_y_Pruebas_Robot_Limpiaplayas.pdf')]
    for src, dst in pairs:
        shutil.copyfile(ROOT / src, ASSETS / dst)
    for f in (ROOT / 'cad/piezas').iterdir():
        shutil.copyfile(f, ASSETS / 'piezas' / f.name)
    for f in (ROOT / 'cad/vistas').glob('*.png'):
        shutil.copyfile(f, ASSETS / 'piezas' / f.name)
    shutil.copyfile(ROOT / 'cad/vistas/inspeccion-piezas.json', ASSETS / 'piezas/inspeccion-piezas.json')
    for f in (ROOT / 'electronica/kicad').iterdir():
        shutil.copyfile(f, ASSETS / 'electronica' / f.name)
    for carpeta in ('fotos-reporte', 'videos'):
        for f in (ROOT / 'evidencias' / carpeta).iterdir():
            shutil.copyfile(f, ASSETS / 'evidencias' / f.name)
    with zipfile.ZipFile(ASSETS / 'firmware/firmware-limpia-playas.zip', 'w', zipfile.ZIP_DEFLATED) as z:
        for f in sorted((ROOT / 'firmware').rglob('*')):
            if f.is_file():
                z.write(f, f.relative_to(ROOT))
    for codigo in sorted((ROOT / 'firmware').glob('placa_*/main.py')):
        shutil.copyfile(codigo, ASSETS / f'firmware/{codigo.parent.name}_main.py')
    render_previews(ASSETS / 'electronica')
    draw_diagrams.main()


# ---------------------------------------------------------------- páginas
class PlainText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_data(self, data):
        self.parts.append(data)


def criteria_box(relevant):
    rows = ''.join(
        f'<tr id="{c["id"]}"><td><span class="criterion-id">{c["id"]}</span></td><td>{esc(c["criterio"])}</td>'
        f'<td>{badge(c["estado"])}</td><td>'
        + (f'<a href="{esc(c["enlace"], quote=True)}">{esc(c["evidencia"] or "Ver sección")}</a>' if c['enlace'] else esc(c['evidencia']))
        + (f'<br><small>Falta: {esc(c["falta"])}</small>' if c['falta'] else '') + '</td></tr>'
        for c in relevant)
    return ('<section class="criteria-box"><h2 id="criterios">Criterios de evaluación de esta sección</h2>'
            '<table><thead><tr><th>ID</th><th>Criterio</th><th>Estado</th><th>Evidencia</th></tr></thead>'
            f'<tbody>{rows}</tbody></table></section>')


SHELL = '''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="Robot limpia playas teleoperado: diseño mecánico, electrónica, programación, integración y pruebas. Integración Mecatrónica, Universidad Iberoamericana."><meta name="theme-color" content="#175b59"><title>{title} · Robot limpia playas</title><link rel="stylesheet" href="assets/style.css"><script src="assets/site.js" defer></script></head>
<body><a class="skip" href="#contenido">Saltar al contenido</a><aside class="sidebar" id="sidebar"><a class="brand" href="index.html"><span class="brand-mark" aria-hidden="true">≈</span><span>ROBOT<strong>Limpia playas</strong></span></a><p class="aside-caption">Integración Mecatrónica · 2026</p><nav aria-label="Documentación">{nav}</nav><div class="aside-bottom">Actualizado · {updated}<br><a href="https://github.com/JoelRioValle/robot-limpia-playas">Repositorio en GitHub</a></div></aside>
<div class="page-shell"><header class="topbar"><button class="menu-button" type="button" aria-expanded="false" aria-controls="sidebar">Menú</button><span class="breadcrumb">Robot limpia playas / <strong>{title}</strong></span><div class="top-actions"><button class="search-button" type="button" id="open-search">Buscar</button><a href="https://github.com/JoelRioValle/robot-limpia-playas">GitHub</a></div></header><div class="document-layout"><main id="contenido" tabindex="-1">{chips}<article>{body}</article>{pager}<footer>Robot limpia playas · Emilio Acuña, Joel Rio Valle Ortiz y Alonso Cruz · Universidad Iberoamericana, 2026.<br>Documentación redactada con apoyo de IA para organizar el texto y generar diagramas; el contenido técnico y las evidencias son del equipo.</footer></main><nav class="page-toc" aria-label="En esta página"><strong>En esta página</strong>{toc}</nav></div></div>
<dialog id="search-dialog" aria-labelledby="search-title"><div class="dialog-heading"><h2 id="search-title">Buscar en la documentación</h2><button type="button" id="close-search" aria-label="Cerrar búsqueda">Cerrar</button></div><label for="search-input">Tema, componente o criterio</label><input id="search-input" type="search" placeholder="Ej. TB6612FNG, escobilla, B15" autocomplete="off"><p id="search-status" role="status">Escribe para encontrar una sección.</p><ul id="search-results"></ul></dialog></body></html>'''


def pin_table(placa):
    with (ROOT / 'datos/conexiones.csv').open(encoding='utf-8-sig') as f:
        rows = [r for r in csv.DictReader(f) if r['placa'] == placa]
    md = ['| Pin ESP | Señal | Destino | Pin destino | Tipo | Nota |', '|---|---|---|---|---|---|']
    md += [f"| {r['gpio']} | {r['senal']} | {r['destino']} | {r['pin_destino']} | {r['tipo']} | {r['nota']} |" for r in rows]
    return '\n'.join(md)


def build_pages():
    for old in DOCS.glob('*.html'):
        old.unlink()
    search = []
    for i, (slug, title) in enumerate(pages):
        md = markdown.Markdown(extensions=['tables', 'fenced_code', 'toc', 'md_in_html'])
        source = (ROOT / 'contenido' / f'{slug}.md').read_text(encoding='utf-8')
        for placa in ('ESP A', 'ESP B'):
            source = source.replace(f'<!-- PINES:{placa} -->', pin_table(placa))
        body = md.convert(source)
        relevant = [c for c in criteria if c['seccion'] == slug]
        chips = ''
        if relevant:
            chips = ('<div class="criterion-links" aria-label="Criterios en esta página"><span>Criterios:</span>'
                     + ''.join(f'<a class="{CLASS[c["estado"]]}" href="#{c["id"]}" title="{esc(c["criterio"])} · {c["estado"]}">{c["id"]}</a>' for c in relevant)
                     + '</div>')
            body += criteria_box(relevant)
        nav = ''.join(f'<a href="{s}.html"' + (' aria-current="page"' if s == slug else '') + f'>{esc(t)}</a>' for s, t in pages)
        toc = ''.join(f'<a href="#{esc(t["id"])}">{esc(t["name"])}</a>'
                      for t in (md.toc_tokens[0].get('children', []) if md.toc_tokens else []) if t['level'] == 2)
        if relevant:
            toc += '<a href="#criterios">Criterios de evaluación</a>'
        pager = '<nav class="pager" aria-label="Páginas del proyecto">'
        for j, label in ((i - 1, 'Anterior'), (i + 1, 'Siguiente')):
            if 0 <= j < len(pages):
                pager += f'<a href="{pages[j][0]}.html"><small>{label}</small><span>{esc(pages[j][1])}</span></a>'
        pager += '</nav>'
        (DOCS / f'{slug}.html').write_text(SHELL.format(title=esc(title), nav=nav, updated=UPDATED, chips=chips,
                                                         body=body, pager=pager, toc=toc), encoding='utf-8')
        plain = PlainText()
        plain.feed(body)
        search.append({'title': title, 'url': f'{slug}.html', 'text': ' '.join(plain.parts)})
        for c in relevant:
            search.append({'title': f'{c["id"]} · {c["criterio"]}', 'url': f'{slug}.html#{c["id"]}', 'text': c['evidencia']})
    (ASSETS / 'search-index.json').write_text(json.dumps(search, ensure_ascii=False, separators=(',', ':')), encoding='utf-8')
    (DOCS / '.nojekyll').touch()


if __name__ == '__main__':
    build_matrix()
    copy_assets()
    build_pages()
    print(f'Generadas {len(pages)} páginas; 31 criterios, {TOTAL} puntos.')
