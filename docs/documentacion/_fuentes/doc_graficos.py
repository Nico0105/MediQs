"""Gráficos de análisis de la Propuesta (buyer persona, benchmarking, SCAMPER y
viabilidad). Se escriben en graficos/*.html y graficos.js los exporta a ../diagramas/*.png."""
from comun import *
os.makedirs(BASE + "/graficos", exist_ok=True)

BASE_CSS = """
@page { size: 960pt 540pt; margin: 0; }
html { height: 538pt; overflow: hidden; }
body { margin:0; width:960pt; height:538pt; background:#0f1d29; font-family: Carlito, Calibri, sans-serif; position:relative; overflow:hidden; color:#1d2b3a; }
.c1 { position:absolute; right:-120pt; top:-40pt; width:420pt; height:420pt; border-radius:50%; background:#16293a; }
.c2 { position:absolute; left:-160pt; bottom:-200pt; width:420pt; height:420pt; border-radius:50%; background:#16293a; }
h1 { position:absolute; left:50pt; top:26pt; margin:0; color:white; font-size:34pt; letter-spacing:-1pt; }
.sub { position:absolute; left:52pt; top:72pt; color:#9fb3c4; font-size:13pt; }
.card { background:#f4f6f8; border-radius:8pt; box-sizing:border-box; }
ul { margin:0; padding-left:15pt; } li { margin:0 0 2.5pt; }
"""
def page(title, sub, inner, css=""):
    return (f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>{title}</title><style>{BASE_CSS}{css}</style></head>'
            f'<body><div class="c1"></div><div class="c2"></div><h1>{title}</h1><div class="sub">{sub}</div>{inner}</body></html>')
def save(name, html_): open(f"{BASE}/graficos/{name}.html", "w", encoding="utf-8").write(html_)
def lis(items): return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

AVATAR = {
 "f": """<svg width="74" height="74" viewBox="0 0 120 120"><circle cx="60" cy="60" r="60" fill="{bg}"/>
<path d="M28 120 C30 92 46 84 60 84 C74 84 90 92 92 120Z" fill="#fff"/><ellipse cx="60" cy="54" rx="20" ry="24" fill="#f3d2b6"/>
<path d="M38 58 C32 26 52 18 64 22 C82 26 88 40 82 62 C80 48 72 40 60 40 C50 40 42 46 38 58Z" fill="#3b2a20"/>
<path d="M38 58 C36 74 38 86 44 90 L42 60Z M82 62 C84 76 82 86 76 90 L78 62Z" fill="#3b2a20"/></svg>""",
 "m": """<svg width="74" height="74" viewBox="0 0 120 120"><circle cx="60" cy="60" r="60" fill="{bg}"/>
<path d="M28 120 C30 92 46 84 60 84 C74 84 90 92 92 120Z" fill="#fff"/><path d="M50 84 L60 100 L70 84Z" fill="#cfd8df"/>
<ellipse cx="60" cy="54" rx="20" ry="24" fill="#f1cfae"/><path d="M40 50 C38 28 54 22 64 24 C80 26 84 38 80 52 C76 40 68 38 60 38 C52 38 44 42 40 50Z" fill="#8a8f96"/>
<rect x="47" y="51" width="11" height="8" rx="2" fill="none" stroke="#333" stroke-width="2"/><rect x="62" y="51" width="11" height="8" rx="2" fill="none" stroke="#333" stroke-width="2"/></svg>""",
}

# ---------------------------------------------------------------- Buyer persona
def persona(av, color, nombre, rol, datos, quote, bloques):
    b = "".join(f'<div class="blk"><div class="bh" style="color:{color}">{t}</div>{lis(i)}</div>' for t, i in bloques)
    return (f'<div class="card pc"><div class="top">{AVATAR[av].format(bg=color)}<div><div class="nm">{nombre}</div><div class="rl">{rol}</div>'
            f'<div class="dt">{datos}</div></div></div><div class="q" style="border-color:{color}">“{quote}”</div>{b}</div>')
bp_css = """
.wrap { position:absolute; left:46pt; top:104pt; width:868pt; display:grid; grid-template-columns:1fr 1fr; gap:24pt; }
.pc { padding:16pt 20pt 12pt; height:412pt; }
.top { display:flex; gap:14pt; align-items:center; }
.nm { font-size:19pt; font-weight:700; } .rl { font-size:11.5pt; color:#4b5563; } .dt { font-size:9.6pt; color:#6b7280; margin-top:2pt; }
.q { font-style:italic; font-size:12.2pt; color:#374151; border-left:3pt solid; padding:2pt 0 2pt 8pt; margin:10pt 0 6pt; }
.blk { margin-top:9pt; } .bh { font-weight:700; font-size:13.5pt; margin-bottom:1pt; }
.blk li { font-size:12pt; line-height:1.32; color:#374151; }
"""
save("buyer_persona", page("Buyer persona", "Quién usa MediQs y quién decide incorporarlo en la clínica", '<div class="wrap">' +
 persona("f", "#6a9a77", "Laura Gómez", "Paciente · 42 años · empleada administrativa", "Nivel tecnológico medio · usa el celular para WhatsApp y el home banking",
  "Quiero saber qué tengo que hacer antes de operarme y que alguien me avise si algo no está bien.",
  [("Objetivos", ["Entender el proceso quirúrgico y cumplir las indicaciones.", "Que su familia sepa en qué etapa está la cirugía.", "Sentirse acompañada en la recuperación."]),
   ("Problemas", ["Indicaciones en papel que se pierden o no se entienden.", "Incertidumbre el día de la cirugía.", "Después del alta no sabe si un síntoma es normal."]),
   ("Cómo la ayuda MediQs", ["Recordatorios 48 y 24 h antes y checklist en la app.", "Ingreso simple con email + DNI, sin contraseña.", "Registro de síntomas con alerta que revisa el médico."])]) +
 persona("m", "#e08a46", "Dr. Martín Ríos", "Director médico · 55 años · clínica oftalmológica", "Decide la compra · 12 a 20 cirugías programadas por día",
  "Necesito ver el estado del quirófano sin llamar a nadie y que recepción deje de atender consultas repetidas.",
  [("Objetivos", ["Ordenar el día quirúrgico y reducir demoras.", "Mejorar la experiencia de pacientes y familias.", "Cumplir con la normativa de datos de salud."]),
   ("Problemas", ["Estados que se informan de palabra o por teléfono.", "Familiares preguntando todo el tiempo en recepción.", "Controles postoperatorios que dependen de que el paciente llame."]),
   ("Cómo lo ayuda MediQs", ["Tablero del día con estados en tiempo real.", "Pantalla de sala con código de seguimiento, sin datos personales.", "Permisos por rol y registro de quién hizo cada cambio."])]) +
 '</div>', bp_css))

# ---------------------------------------------------------------- Benchmarking
SI, NO, PA = ('<span class="ok">✓</span>', '<span class="no">✗</span>', '<span class="pa">Parcial</span>')
crit = ["Seguimiento del paciente", "Estados en tiempo real", "Información para familiares", "Proceso quirúrgico completo (pre, intra y post)", "Enfoque principal"]
bench = [
 ("Walkway", [SI, PA, NO, NO, "Seguimiento del paciente y tratamientos"]),
 ("AgendaPro", [PA, NO, NO, NO, "Turnos y administración"]),
 ("GNU Health", [SI, NO, NO, NO, "Gestión hospitalaria general"]),
 ("Torin", [NO, SI, NO, NO, "Control interno del quirófano"]),
 ("MediQs", [SI, SI, SI, SI, "Seguimiento quirúrgico integral"]),
]
head = "<tr><th>Aplicación</th>" + "".join(f"<th>{c}</th>" for c in crit) + "</tr>"
rows = "".join(f'<tr class="{"me" if n == "MediQs" else ""}"><td class="n">{n}</td>' + "".join(f"<td>{v}</td>" for v in vals) + "</tr>" for n, vals in bench)
bm_css = """
.tb { position:absolute; left:46pt; top:108pt; width:868pt; padding:10pt 14pt; }
table { width:100%; border-collapse:collapse; font-size:12.5pt; }
th { text-align:center; color:#1d2b3a; font-size:11.5pt; padding:8pt 6pt; border-bottom:2pt solid #1d2b3a; }
td { text-align:center; padding:14pt 6pt; border-bottom:1pt solid #d5dde3; color:#374151; }
td.n { text-align:left; font-weight:700; font-size:14pt; color:#1d2b3a; } td:last-child { font-size:11pt; }
tr.me td { background:#e3efe7; } tr.me td.n { color:#2f6b45; }
.ok { color:#2f8f57; font-size:18pt; font-weight:700; } .no { color:#c4513a; font-size:17pt; } .pa { color:#b8860b; font-size:12pt; font-weight:700; background:#fbefc9; border-radius:9pt; padding:2pt 9pt; }
.ley { position:absolute; left:52pt; bottom:20pt; color:#9fb3c4; font-size:11pt; }
"""
save("benchmarking", page("Benchmarking", "Comparación de MediQs con las soluciones del mercado",
 f'<div class="card tb"><table><thead>{head}</thead><tbody>{rows}</tbody></table></div>'
 '<div class="ley">✓ cubre la funcionalidad &nbsp;·&nbsp; Parcial: la cubre en forma parcial o limitada &nbsp;·&nbsp; ✗ no la cubre</div>', bm_css))

# ---------------------------------------------------------------- SCAMPER
sc = [("S", "Sustituir", "#6a9a77", "Llamados y mensajes sueltos por notificaciones automáticas (push y email) y por la pantalla de la sala."),
      ("C", "Combinar", "#3b9bd1", "El seguimiento médico con el acompañamiento al paciente y a su familia en una sola plataforma."),
      ("A", "Adaptar", "#8a6fc4", "Las apps de seguimiento continuo de salud, llevadas al contexto quirúrgico."),
      ("M", "Modificar", "#e08a46", "Lenguaje y pantallas simples; ingreso del paciente con email + DNI, sin contraseña."),
      ("P", "Proponer otro uso", "#d9ad33", "Usar los estados registrados para organizar mejor el día del quirófano (tablero del día)."),
      ("E", "Eliminar", "#c4513a", "Planillas en papel y consultas repetidas en recepción."),
      ("R", "Reorganizar", "#2f8f8a", "El sistema guía al paciente y avisa al médico sólo cuando detecta una posible complicación.")]
cards = "".join(f'<div class="card sc"><div class="lt" style="background:{c}">{l}</div><div><div class="tt">{t}</div><p>{d}</p></div></div>' for l, t, c, d in sc)
sc_css = """
.grid { position:absolute; left:46pt; top:106pt; width:868pt; display:grid; grid-template-columns:repeat(4,1fr); gap:16pt; }
.sc { padding:14pt 14pt; height:190pt; display:flex; flex-direction:column; gap:8pt; }
.lt { width:38pt; height:38pt; border-radius:50%; color:white; font-weight:700; font-size:21pt; display:flex; align-items:center; justify-content:center; }
.tt { font-size:15pt; font-weight:700; } .sc p { margin:4pt 0 0; font-size:12.6pt; line-height:1.35; color:#4b5563; }
.idea { background:#16293a; border:1.5pt dashed #9fb3c4; color:#e6edf3; padding:16pt; font-size:12.5pt; line-height:1.4; display:flex; align-items:center; }
"""
save("scamper", page("SCAMPER", "Técnica aplicada para definir la idea de MediQs",
 f'<div class="grid">{cards}<div class="card idea"><div><b>Idea resultante:</b> un sistema web y móvil que sigue el proceso quirúrgico completo, con una pantalla en la sala de espera que muestra el código de seguimiento.</div></div></div>', sc_css))

# ---------------------------------------------------------------- Viabilidad
vb = [("Técnica", "#6a9a77", "Viable", "Tecnologías conocidas y gratuitas. Tiempo real (Socket.IO), push y seguridad ya funcionan en el sistema."),
      ("Operativa", "#3b9bd1", "Viable", "Usa las computadoras de la clínica, un televisor y el celular del paciente. Riesgo: que el personal no actualice los estados."),
      ("Temporal", "#d9ad33", "Viable con MVP cerrado", "Una sola persona: el MVP queda acotado y desplegado antes de la entrega del 21/12/2026."),
      ("Financiera", "#e08a46", "Viable", "Desarrollo sin costo de licencias y demo en planes gratuitos. Modelo de suscripción mensual en tres planes."),
      ("Legal", "#c4513a", "Viable", "Cumple las leyes 25.326 y 26.529: código en la pantalla pública, permisos por rol y trazabilidad.")]
cards = "".join(f'<div class="card vb"><div class="bar" style="background:{c}"></div><div class="tt">{t}</div><div class="vd" style="color:{c}">● {v}</div><p>{d}</p></div>' for t, c, v, d in vb)
vb_css = """
.grid { position:absolute; left:46pt; top:110pt; width:868pt; display:grid; grid-template-columns:repeat(5,1fr); gap:14pt; }
.vb { padding:0 14pt 14pt; height:262pt; overflow:hidden; }
.bar { height:8pt; margin:0 -14pt 12pt; border-radius:8pt 8pt 0 0; }
.tt { font-size:17pt; font-weight:700; } .vd { font-size:12pt; font-weight:700; margin:4pt 0 8pt; }
.vb p { margin:0; font-size:13.4pt; line-height:1.4; color:#4b5563; }
.concl { position:absolute; left:46pt; top:396pt; width:868pt; padding:14pt 18pt; font-size:13pt; line-height:1.4; }
"""
save("viabilidad", page("Análisis de viabilidad", "Resumen de las cinco factibilidades evaluadas", f'<div class="grid">{cards}</div>'
 '<div class="card concl"><b>Conclusión:</b> MediQs es viable. El éxito depende menos de la tecnología que de respetar el MVP y de que la clínica actualice los estados en el momento.</div>', vb_css))
