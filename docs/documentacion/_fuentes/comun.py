"""Plantillas compartidas para generar la documentación de MediQs en PDF,
con el formato institucional de la Escuela Da Vinci (plantilla PL04)."""
import html, os
BASE = os.path.dirname(os.path.abspath(__file__))
DIAG = os.path.join(BASE, "..", "diagramas")
TEAL = "#0a6a6e"

# ---------------------------------------------------------------------------
# Formato institucional «Escuela Da Vinci» (plantilla PL04, Formulario de
# Propuesta de Proyecto versión 2018.06): carta, Arial 10 pt, encabezado con
# logo en recuadro, pie con línea rosa y «Página N», portada alineada a la
# derecha, tabla de contenidos y títulos numerados (nivel 1 en versalitas).
# El encabezado y el pie los dibuja render.js a partir de data-dv-*.
# ---------------------------------------------------------------------------
import re
PINK = "#ffa0a0"
FICHA_CSS = """
@page { size: Letter; margin: 1.18in 1in 1.12in 1in; }
* { box-sizing: border-box; }
body { font-family: Arial, 'Liberation Sans', sans-serif; font-size: 10pt; color: #000; line-height: 1.5; margin: 0; }
.cover { height: 7.6in; position: relative; break-after: page; }
.cover .lines { position: absolute; top: 1.9in; right: 0.55in; text-align: right; font-size: 15pt; line-height: 1.5; width: 5.6in; }
.cover .rule { position: absolute; top: 3.95in; right: 0.55in; width: 3.75in; height: 4.5pt; background: #ffa0a0; }
.cover .ver { position: absolute; top: 4.25in; right: 0.55in; width: 3.75in; text-align: center; font-weight: bold; font-size: 11pt; }
.toc { break-after: page; padding-left: 0.3in; }
.toc h4 { font-size: 14pt; font-weight: bold; margin: 0.1in 0 0.25in; }
.toc .e { display: flex; font-size: 9pt; margin: 0 0 9pt; }
.toc .e .n { width: 0.45in; flex: none; }
.toc .e.l1 { font-variant: small-caps; font-size: 10pt; margin-top: 14pt; }
.toc .e.l1 .t { flex: 1; } .toc .e.l2 { padding-left: 0; } .toc .e.l2 .n { padding-left: 0; }
.toc .e.l2 .t { padding-left: 0.25in; flex: 1; }
.toc .e .p { width: 0.4in; text-align: right; }
.toc .hist { margin-top: 0.35in; }
h1.n { font-size: 14pt; font-weight: bold; font-variant: small-caps; margin: 22pt 0 10pt; padding-bottom: 3pt; border-bottom: 0.75pt solid #000; break-after: avoid; }
h2.n { font-size: 12pt; font-weight: bold; margin: 16pt 0 8pt; padding: 0 0 3pt 0.08in; border-bottom: 0.75pt solid #000; break-after: avoid; }
h1.n .num, h2.n .num { display: inline-block; min-width: 0.32in; }
h3 { font-size: 10.5pt; font-weight: bold; margin: 12pt 0 4pt; break-after: avoid; }
p { text-align: justify; margin: 0 0 9pt; }
ul, ol { margin: 0 0 9pt; padding-left: 0.42in; } li { margin: 1pt 0; }
table { width: 100%; border-collapse: collapse; margin: 6pt 0 12pt; font-size: 9pt; line-height: 1.45; }
th { background: #d9d9d9; color: #000; font-weight: bold; text-align: center; padding: 4pt 5pt; border: 0.75pt solid #000; }
td { border: 0.75pt solid #000; padding: 3pt 5pt; vertical-align: top; text-align: left; }
table.spec td:first-child { background: #d9d9d9; font-weight: bold; width: 32%; }
tr { break-inside: avoid; }
table.ids td:first-child, table.ids th:first-child { white-space: nowrap; width: 1%; }
figure { margin: 10pt 0; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; }
figcaption { font-style: italic; font-size: 8.5pt; margin-top: 4pt; }
.note { border: 0.75pt solid #000; background: #f2f2f2; padding: 6pt 9pt; margin: 6pt 0 12pt; font-size: 9pt; }
.pb { break-before: page; }
.muted { color: #444; }
.small { font-size: 8.5pt; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.5pt; }
"""

AUTOR = "Escolar Nicolas"
VERSION = "1.2"

def esc(s): return html.escape(s, quote=False)

def _numerar(body):
    """Quita el <h1> del título y numera h2 → «1 Título» (nivel 1) y h3 → «1.1 Título» (nivel 2)."""
    body = re.sub(r"<h1>.*?</h1>", "", body, count=1, flags=re.S)
    i = body.find("<h2")
    if i > 0 and re.sub(r"<[^>]+>|\s", "", body[:i]):
        body = "<h2>Introducción</h2>" + body   # texto previo al primer título
    toc, n1, n2 = [], 0, 0
    def limpiar(t): return re.sub(r"^\s*\d+(\.\d+)*\.?\s+", "", t)
    def rep(m):
        nonlocal n1, n2
        tag, attrs, txt = m.group(1), m.group(2) or "", limpiar(m.group(3))
        if tag == "h2":
            n1 += 1; n2 = 0; num = str(n1); lvl = 1; out = "h1"
        else:
            if n1 == 0: return m.group(0)
            n2 += 1; num = f"{n1}.{n2}"; lvl = 2; out = "h2"
        k = f"t{len(toc)}"
        toc.append((lvl, num, re.sub(r"<[^>]+>", "", txt), k))
        extra = " ".join(re.findall(r'class="([^"]*)"', attrs))
        return f'<{out} class="{("n " + extra).strip()}" id="{k}"><span class="num">{num}</span> {txt}</{out}>'
    body = re.sub(r"<(h2|h3)((?:\s[^>]*)?)>(.*?)</\1>", rep, body, flags=re.S)
    return body, toc

def ficha(title, body, landscape=False, header=None, form=None, cover_kind=None, hist=None):
    """Documento con el formato institucional Escuela Da Vinci.
    title: nombre del archivo («MediQs - X»); header: texto del encabezado (derecha);
    form: segunda línea del pie; cover_kind: texto de la 2.ª línea de la portada."""
    doc = title.replace("MediQs - ", "")
    header = header or doc
    form = form or f"MediQs · {doc} · Trabajo Final de Carrera, versión {VERSION}"
    kind = (cover_kind or doc).upper()
    body, toc = _numerar(body)
    css = FICHA_CSS + ("@page { size: Letter landscape; margin: 1.15in 0.9in 1.05in 0.9in; } .cover{height:4.9in} .cover .lines{top:0.9in} .cover .rule{top:2.95in} .cover .ver{top:3.2in} figure img{max-height:5.0in;width:auto!important;max-width:100%}" if landscape else "")
    cover = f"""<div class="cover"><div class="lines">CARRERA: ANALISIS DE SISTEMAS<br>{esc(kind)} – TRABAJO FINAL DE CARRERA<br>
(MediQs - Sistema de Seguimiento de Cirugías especializadas)<br>({AUTOR})</div><div class="rule"></div>
<div class="ver">Versión {VERSION}</div></div>"""
    ent = "".join(f'<div class="e l{l}"><span class="n">{n}</span><span class="t">{esc(t)}</span><span class="p" data-k="{k}"></span></div>' for l, n, t, k in toc)
    tocdiv = f'<div class="toc"><h4>Tabla de Contenidos</h4>{ent}{hist or ""}</div>' if toc else ""
    return f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{esc(title)}</title>
<style>{css}</style></head><body data-dv-header="{esc(header)}" data-dv-form="{esc(form)}">
{cover}{tocdiv}{body}</body></html>"""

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
