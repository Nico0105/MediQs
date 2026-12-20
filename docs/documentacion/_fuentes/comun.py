"""Plantillas compartidas para generar la documentación de MediQs en PDF.

Estilo "ficha": el mismo de los PDF entregados (Casos de uso, Diagrama de
componentes): Poppins, encabezado "MediQs · Sistema de Seguimiento de
Cirugías Especializadas", títulos verde azulado (#0a6a6e) y tablas con
cabecera de color.
"""
import html, os
BASE = os.path.dirname(os.path.abspath(__file__))
DIAG = os.path.join(BASE, "..", "diagramas")
TEAL = "#0a6a6e"

FICHA_CSS = f"""
@page {{ size: Letter; margin: 0.85in 0.9in 0.8in 0.9in; }}
* {{ box-sizing: border-box; }}
body {{ font-family: 'Poppins', sans-serif; font-size: 9.6pt; color: #1d2b2f; line-height: 1.75; margin: 0; }}
.brand {{ display:flex; align-items: baseline; gap: 8px; border-bottom: 1px solid #d3e7e7; padding-bottom: 6px; margin-bottom: 18px; }}
.brand b {{ color: {TEAL}; font-size: 12pt; font-weight: 700; }}
.brand span {{ color: #5b7a80; font-size: 8pt; }}
h1 {{ color: {TEAL}; font-size: 20pt; font-weight: 700; margin: 0 0 10px; line-height: 1.3; }}
h2 {{ color: {TEAL}; font-size: 13.5pt; font-weight: 700; margin: 22px 0 8px; line-height: 1.3; break-after: avoid; }}
h3 {{ color: #16323a; font-size: 10.5pt; font-weight: 600; margin: 14px 0 4px; break-after: avoid; }}
p {{ text-align: justify; margin: 0 0 8px; }}
ul, ol {{ margin: 0 0 8px; padding-left: 20px; }} li {{ margin: 1px 0; }}
table {{ width: 100%; border-collapse: collapse; margin: 6px 0 12px; font-size: 8.6pt; line-height: 1.55; }}
th {{ background: {TEAL}; color: white; text-align: left; font-weight: 600; padding: 6px 7px; }}
td {{ border: 1px solid #d3e7e7; padding: 6px 7px; vertical-align: top; }}
tr:nth-child(even) td {{ background: #f6fbfb; }}
table.spec td:first-child {{ background: #e9f3f4; color: {TEAL}; font-weight: 600; width: 48%; }}
tr {{ break-inside: avoid; }}
table.ids td:first-child, table.ids th:first-child {{ white-space: nowrap; width: 1%; }}
figure {{ margin: 12px 0; text-align: center; break-inside: avoid; }}
figure img {{ max-width: 100%; }}
figure.bg {{ background: #f6fcfc; padding: 10px; }}
figcaption {{ font-style: italic; color: #5b7a80; font-size: 8pt; margin-top: 6px; }}
.note {{ background: #f2f8f8; border-left: 3px solid {TEAL}; padding: 8px 12px; margin: 8px 0 12px; font-size: 9pt; }}
.pb {{ break-before: page; }}
.muted {{ color: #5b7a80; }}
.small {{ font-size: 8.4pt; }}
"""

def esc(s): return html.escape(s, quote=False)

def ficha(title, body, landscape=False):
    css = FICHA_CSS + ("@page { size: Letter landscape; margin: 0.6in 0.7in; }" if landscape else "")
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{esc(title)}</title>
<style>{css}</style></head><body>
<div class="brand"><b>MediQs</b><span>·</span><span>Sistema de Seguimiento de Cirugías Especializadas</span></div>
{body}</body></html>"""

def table(headers, rows, cls=""):
    h = "".join(f"<th>{c}</th>" for c in headers)
    r = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>" for row in rows)
    return f'<table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table>'

def spec(pairs):
    r = "".join(f"<tr><td>{k}</td><td>{v}</td></tr>" for k, v in pairs)
    return f'<table class="spec"><tbody>{r}</tbody></table>'

def fig(name, caption, width="100%", bg=False):
    path = os.path.abspath(os.path.join(DIAG, name))
    return f'<figure class="{"bg" if bg else ""}"><img src="file://{path}" style="width:{width}"><figcaption>{caption}</figcaption></figure>'

def ul(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
def ol(items): return "<ol>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

def write(name, content):
    p = os.path.join(BASE, "html", name + ".html")
    open(p, "w", encoding="utf-8").write(content)
    return p
