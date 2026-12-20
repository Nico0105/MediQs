from comun import *
os.makedirs(BASE+"/graficos", exist_ok=True)

# ===================================================== Análisis de Viabilidad
viab = """
<h1>Análisis de Viabilidad</h1>

<h2>Factibilidad Técnica</h2>
<p>MediQs está construido con herramientas que ya venía usando en la carrera y en proyectos propios: React para
el panel web, React Native con Expo para la app del paciente, Node.js con Express para el servidor, PostgreSQL
como base de datos y Prisma para trabajar con ella desde TypeScript. Lo que no conocía al empezar fue lo que más
tiempo me llevó aprender: la comunicación en tiempo real, las notificaciones push con Firebase Cloud Messaging y
qué cuidados de seguridad hacen falta cuando se guardan datos de salud. Hoy esas tres cosas funcionan en el
sistema, así que la parte técnica ya no es una suposición sino algo comprobado.</p>
<p>Elegí tener un servidor propio en lugar de un servicio ya armado tipo Firebase como base de datos. La razón
es que la información de MediQs está muy relacionada entre sí (un paciente tiene cirugías, cada cirugía tiene
su historial de estados, su checklist, sus controles y sus alertas) y necesitaba poder decir con certeza quién
cambió qué y cuándo. Una base relacional resuelve eso de forma natural. El precio es tener que mantener un
servidor, algo que con un servicio como Render resulta manejable.</p>
<p>Para que los cambios de estado se vean al instante uso <b>Socket.IO</b> dentro del mismo servidor Express: no
depende de un servicio pago, los datos no salen de la infraestructura del proyecto y queda todo en un mismo lugar.
Es el único mecanismo de tiempo real del sistema.</p>
<p>Tampoco armé una aplicación distinta para cada tipo de usuario. Las diferencias entre un médico, una
recepcionista o un jefe de quirófano no están en las pantallas sino en lo que cada uno puede ver o modificar,
por eso hay una sola aplicación web para el personal y una matriz de permisos por rol que el servidor revisa en
cada pedido. El paciente tiene su portal (web y app) y el familiar no necesita cuenta: mira la pantalla de la sala
de espera, que muestra <b>sólo el código de seguimiento</b> de la cirugía (por ejemplo CAT-01), dónde está el
paciente y en qué etapa, sin ningún dato personal.</p>

<h2>Factibilidad Operativa</h2>
<p>El sistema no necesita equipamiento especial: alcanza con las computadoras que ya tiene la clínica, un
televisor para la sala de espera y el celular del paciente. Las tareas nuevas son pocas y simples: cargar al
paciente y su cirugía, tildar el checklist y tocar el botón del siguiente estado cuando el paciente entra o sale
del quirófano.</p>
<p>El riesgo que veo no es técnico sino de costumbre. Si el personal no actualiza los estados en el momento, la
pantalla de la sala deja de ser confiable y los familiares vuelven a preguntar en recepción. Por eso propongo
acompañar la puesta en marcha con una regla clara de quién cambia cada estado (el jefe de quirófano o el
enfermero a cargo) y con una carga inicial de datos asistida. Además, como se trabaja con datos de salud, cada
rol ve sólo lo que necesita y las alertas de complicaciones postoperatorias las valida siempre un médico,
que las confirma o las descarta dejando su observación.</p>

<h2>Factibilidad Temporal</h2>
<p>Al ser una sola persona, el mayor peligro es que el proyecto crezca más rápido de lo que puedo terminarlo.
Para evitarlo definí un MVP cerrado y dejé por escrito qué queda afuera:</p>
<ul>
<li><b>Dentro del MVP:</b> gestión de pacientes, cirugías, turnos y quirófanos; flujo de estados en tiempo real
con checklist obligatorio; pantalla de sala con código de seguimiento; portal del paciente en web y app con
registro de síntomas; alertas de complicaciones validadas por el médico; notificaciones push y emails.</li>
<li><b>Fuera del MVP:</b> recordatorios de medicación con control de adherencia, exportación de la historia clínica
en PDF, reportes y métricas, integración con obras sociales o sistemas hospitalarios, cobro de suscripciones,
firma digital del consentimiento y varias sedes por institución.</li>
</ul>
<p>Con ese límite, el cronograma del diagrama de Gantt muestra que el MVP está terminado, probado y desplegado en
Render antes de la entrega final del 21 de diciembre de 2026. Generar el APK de Android queda para después de esa fecha.</p>

<h2>Factibilidad Financiera</h2>
<p>Desarrollar MediQs prácticamente no tuvo costo: todas las herramientas son gratuitas o de código abierto
(React, Node.js, Express, PostgreSQL, Prisma, Socket.IO, Git y GitHub). Para la demo, el sistema corre en los
planes gratuitos de Render; Firebase Cloud Messaging y Brevo también tienen planes gratuitos que alcanzan para el
volumen de una clínica chica. Para una clínica real habría que pasar a planes pagos de servidor y base de datos,
que siguen siendo costos mensuales bajos.</p>
<p>La idea de negocio es cobrar una suscripción mensual con tres planes según el tamaño de la institución.
Para la clínica es más fácil pagar un abono que hacer una inversión grande al principio, y para el proyecto es un
ingreso previsible. Cuando se implemente el cobro (por ejemplo con Mercado Pago) habrá que descontar la comisión
por cada pago al calcular la ganancia real.</p>

<h2>Factibilidad Legal</h2>
<p>Como se manejan datos de salud, el sistema tiene que cumplir la Ley 25.326 de Protección de Datos Personales
(los datos de salud son sensibles) y la Ley 26.529 de Derechos del Paciente e Historia Clínica. MediQs lo resuelve
mostrando sólo el código en la pantalla pública, limitando el acceso por rol, guardando quién y cuándo hace cada
cambio y dejando que el paciente vea su propia información. El detalle está en el documento «Marco legal».</p>

<h2>Conclusión General</h2>
<p>MediQs es viable. Las decisiones que tomé (servidor propio con base relacional, Socket.IO para el tiempo real,
permisos por rol en lugar de aplicaciones separadas y una pantalla de sala que no expone datos personales)
priorizan que el sistema sea simple de mantener y confiable con la información. Lo que más va a definir el éxito
no es la tecnología sino respetar el MVP y que la clínica adopte la costumbre de actualizar los estados en el
momento.</p>
"""
write("MediQs - Analisis de Viabilidad", ficha("MediQs - Analisis de Viabilidad", viab, header="Análisis de Viabilidad"))

# ===================================================== Mapa de empatía (estilo Canva)
person_svg = """<svg width="120" height="140" viewBox="0 0 120 140" xmlns="http://www.w3.org/2000/svg">
<path d="M20 138 C22 112 40 100 60 100 C80 100 98 112 100 138" fill="#fff" stroke="#111" stroke-width="3"/>
<path d="M48 88 L48 104 L72 104 L72 88" fill="#fff" stroke="#111" stroke-width="3"/>
<ellipse cx="60" cy="62" rx="26" ry="31" fill="#fff" stroke="#111" stroke-width="3"/>
<path d="M33 52 C30 22 52 12 70 16 C88 20 96 36 88 56 C84 44 76 40 70 46 C62 38 48 42 44 50 C40 46 36 48 33 52 Z" fill="#111"/>
<circle cx="70" cy="64" r="2.5" fill="#111"/><path d="M68 78 C72 80 76 80 80 77" stroke="#111" stroke-width="2.5" fill="none"/>
<path d="M34 64 C28 62 28 74 35 74" stroke="#111" stroke-width="3" fill="#fff"/>
</svg>"""
def bl(items): return "<ul>"+"".join(f"<li>{i}</li>" for i in items)+"</ul>"
emp = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>Mapa De Empatía - MediQs</title><style>
@page {{ size: 768pt 576pt; margin: 0; }}
body {{ margin:0; width:768pt; height:574pt; position:relative; font-family: Roboto, sans-serif; color:#111; overflow:hidden; }}
.t {{ position:absolute; left:22pt; top:18pt; font-family:Poppins; font-weight:700; font-size:15pt; }}
svg.lines {{ position:absolute; left:0; top:0; }}
.q {{ position:absolute; font-size:13pt; text-align:center; }}
.b {{ position:absolute; font-size:8.8pt; line-height:1.25; }}
.b ul {{ margin:0; padding-left:14pt; }} .b li {{ margin:0 0 1.5pt; }}
.p {{ position:absolute; left:330pt; top:190pt; }}
</style></head><body>
<div class="t">Mapa De Empatía - &nbsp;MediQs</div>
<svg class="lines" width="768pt" height="576pt" viewBox="0 0 768 576">
 <line x1="60" y1="75" x2="345" y2="232" stroke="#111" stroke-width="1.6"/>
 <line x1="708" y1="75" x2="425" y2="232" stroke="#111" stroke-width="1.6"/>
 <line x1="345" y1="298" x2="58" y2="440" stroke="#111" stroke-width="1.6"/>
 <line x1="425" y1="298" x2="710" y2="440" stroke="#111" stroke-width="1.6"/>
 <line x1="58" y1="440" x2="710" y2="440" stroke="#111" stroke-width="1.6"/>
 <line x1="384" y1="470" x2="384" y2="555" stroke="#111" stroke-width="1.2"/>
</svg>
<div class="q" style="left:250pt;top:66pt;width:268pt">¿Qué piensa y siente?</div>
<div class="b" style="left:262pt;top:95pt;width:250pt">{bl(["Ansiedad e incertidumbre por no saber cómo evoluciona la cirugía.","Necesita sentirse informado y contenido durante la espera.","Teme que algo salga mal y no enterarse a tiempo.","Le preocupa molestar de más al personal."])}</div>
<div class="q" style="left:62pt;top:196pt;width:120pt">¿Qué oye?</div>
<div class="b" style="left:40pt;top:236pt;width:200pt">{bl(["Comentarios de otros familiares.","Respuestas parciales del personal.","Llamados por altavoz que suelen tensar a las personas."])}</div>
<div class="q" style="left:560pt;top:196pt;width:120pt">¿Qué ve?</div>
<div class="b" style="left:530pt;top:228pt;width:200pt">{bl(["Una sala de espera sin información clara.","Personal ocupado que no siempre puede atenderlo.","Otros familiares también preguntando.","Un reloj que parece no avanzar."])}</div>
<div class="q" style="left:290pt;top:320pt;width:190pt">¿Qué dice y hace?</div>
<div class="b" style="left:262pt;top:356pt;width:250pt">{bl(["Pregunta una y otra vez en recepción.","Llama por teléfono a otros familiares.","Se levanta a caminar y a buscar novedades.","Mira el celular esperando una actualización."])}</div>
<div class="p">{person_svg}</div>
<div class="q" style="left:110pt;top:452pt;width:170pt">¿Qué le duele?</div>
<div class="b" style="left:46pt;top:478pt;width:318pt">{bl(["No tiene información en tiempo real sobre el estado de la cirugía.","La incertidumbre le genera ansiedad y cansancio.","Depende de preguntar al personal, que está ocupado.","Siente que estorba o molesta al pedir novedades."])}</div>
<div class="q" style="left:480pt;top:452pt;width:170pt">¿A qué aspira?</div>
<div class="b" style="left:408pt;top:478pt;width:330pt">{bl(["Busca el código de seguimiento de su familiar en la pantalla de la sala y ve en vivo en qué etapa está.","Siente tranquilidad al seguir el avance por etapas.","Reduce la necesidad de preguntar al personal.","Se entera a tiempo, sin depender de un aviso verbal."])}</div>
</body></html>"""
open(BASE+"/graficos/mapa_empatia.html","w").write(emp)

# ===================================================== FODA (estilo diapositiva)
def card(color, title, text):
    return f'<div class="card"><div class="h"><span style="background:{color}"></span>{title}</div><p>{text}</p></div>'
foda = f"""<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>MediQs - FODA</title><style>
@page {{ size: 960pt 540pt; margin: 0; }}
html {{ height:538pt; overflow:hidden; }}
body {{ margin:0; width:960pt; height:538pt; background:#0f1d29; font-family: Carlito, Calibri, sans-serif; position:relative; overflow:hidden; }}
.c1 {{ position:absolute; right:-120pt; top:-40pt; width:420pt; height:420pt; border-radius:50%; background:#16293a; }}
.c2 {{ position:absolute; left:-160pt; bottom:-200pt; width:420pt; height:420pt; border-radius:50%; background:#16293a; }}
h1 {{ position:absolute; left:58pt; top:30pt; margin:0; color:white; font-size:38pt; letter-spacing:-1pt; }}
.grid {{ position:absolute; left:50pt; top:124pt; width:860pt; display:grid; grid-template-columns:1fr 1fr; gap:22pt 26pt; }}
.card {{ background:#f4f6f8; border-radius:8pt; padding:22pt 34pt 18pt 38pt; height:177pt; box-sizing:border-box; }}
.h {{ display:flex; align-items:center; gap:22pt; font-size:21pt; color:#1d2b3a; letter-spacing:-0.5pt; margin-bottom:12pt; }}
.h span {{ width:34pt; height:34pt; border-radius:50%; display:inline-block; }}
.card p {{ margin:0; color:#4b5563; font-size:12.6pt; line-height:1.45; }}
</style></head><body><div class="c1"></div><div class="c2"></div>
<h1>Análisis FODA</h1>
<div class="grid">
{card("#6a9a77","Fortalezas","Seguimiento del proceso quirúrgico completo y en tiempo real (Socket.IO), con pantalla de sala que protege la privacidad mostrando sólo el código de seguimiento. Alertas de complicaciones validadas por el médico, control de acceso por roles y TypeScript en todas las capas.")}
{card("#e08a46","Oportunidades","Creciente digitalización de la salud privada y demanda de mejor comunicación con pacientes y familias. Pocas soluciones cubren el proceso quirúrgico integral (pre, intra y postoperatorio) e incluyen a los familiares.")}
{card("#d9ad33","Debilidades","Proyecto desarrollado por una sola persona para un alcance amplio. Todavía no hay pruebas automatizadas ni APK publicado, y la adopción depende de que el personal actualice los estados en el momento.")}
{card("#c4513a","Amenazas","Competidores consolidados (Walkway, AgendaPro, GNU Health, Torin). Exigencias de la Ley 25.326 y la Ley 26.529 sobre datos de salud, y resistencia al cambio en las instituciones.")}
</div></body></html>"""
open(BASE+"/graficos/foda.html","w").write(foda)

body = f"""<h1>Mapa de Empatía</h1>
<h2>Introducción</h2>
<p>El mapa de empatía se construyó desde la mirada del <b>familiar que espera en la sala</b> mientras operan a su
ser querido, que es el usuario que más sufre la falta de información en el proceso actual. Sirvió para decidir
qué tiene que mostrar la pantalla de la sala de espera y por qué muestra el código de seguimiento en lugar del
nombre del paciente.</p>
<h2>Mapa de empatía del familiar</h2>
{fig("mapa_empatia.png","Figura 1. Mapa de empatía del familiar en la sala de espera.", width="88%")}
<h2>Conclusiones</h2>
{ul(["El dolor principal es la <b>incertidumbre</b>: no saber en qué etapa está la cirugía.",
 "La solución tiene que informar <b>sin depender del personal</b>, que está ocupado.",
 "La información tiene que ser pública para la sala pero <b>sin datos personales</b>: por eso se muestra el código de seguimiento (por ejemplo CAT-01) que recibe el familiar al ingresar.",
 "La etapa tiene que actualizarse <b>en tiempo real</b> (Socket.IO) para que la pantalla sea confiable."])}"""
write("MediQs - Mapa de Empatia", ficha("MediQs - Mapa de Empatia", body, landscape=True, header="Mapa de Empatía"))

body = f"""<h1>Análisis FODA</h1>
<h2>Matriz FODA</h2>
{fig("foda.png","Figura 1. Análisis FODA de MediQs.", width="86%")}
<h2>Estrategias que surgen del análisis</h2>
{table(["Cruce","Estrategia"],[
 ("Fortalezas + Oportunidades","Ofrecer a clínicas especializadas una solución que cubre las tres etapas de la cirugía e incluye a los familiares, algo que la competencia no tiene."),
 ("Debilidades + Oportunidades","Mantener el MVP cerrado y sumar funciones (reportes, medicación, integraciones) recién cuando haya clínicas usando el sistema."),
 ("Fortalezas + Amenazas","Usar la pantalla con código de seguimiento, el control de acceso por rol y la trazabilidad como argumento de cumplimiento de las leyes 25.326 y 26.529."),
 ("Debilidades + Amenazas","Acompañar la puesta en marcha con una regla clara de quién cambia cada estado y una carga inicial asistida, para bajar la resistencia al cambio."),
])}"""
write("MediQs - FODA", ficha("MediQs - FODA", body, landscape=True, header="Análisis FODA"))
