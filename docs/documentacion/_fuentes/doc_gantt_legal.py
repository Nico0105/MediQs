from comun import *
from datetime import date

# ======================================================= Gantt
START, END = date(2026,4,1), date(2027,1,1)
SPAN = (END-START).days
fases = [
 ("Análisis", [
  ("Relevamiento y entrevista a jefa de quirófano", date(2026,4,6), date(2026,4,24), "ok"),
  ("Mapa de empatía, buyer persona y benchmarking", date(2026,4,20), date(2026,5,8), "ok"),
  ("Propuesta PL04 v1.0 (documento de alcance)", date(2026,5,4), date(2026,5,13), "ok"),
 ]),
 ("Diseño", [
  ("Modelo de datos, clases y arquitectura", date(2026,5,14), date(2026,5,31), "ok"),
  ("Prototipo de interfaz", date(2026,5,25), date(2026,6,4), "ok"),
 ]),
 ("Desarrollo núcleo", [
  ("Autenticación, usuarios, pacientes y cirugías", date(2026,5,29), date(2026,6,14), "ok"),
  ("Backend Express + PostgreSQL / Prisma", date(2026,6,10), date(2026,6,16), "ok"),
  ("Estados en tiempo real (Socket.IO) y pantalla de sala", date(2026,6,16), date(2026,6,28), "ok"),
  ("App móvil: base y tablero público", date(2026,6,16), date(2026,6,30), "ok"),
 ]),
 ("Cuidado del paciente", [
  ("Checklist, síntomas, postoperatorio y rol paciente", date(2026,7,1), date(2026,7,29), "ok"),
  ("Notificaciones push (FCM) y emails (Brevo)", date(2026,7,15), date(2026,7,29), "ok"),
  ("Auditoría técnica y rediseño del frontend", date(2026,7,29), date(2026,8,19), "ok"),
 ]),
 ("Documentación y ajustes", [
  ("Viabilidad, casos de uso, componentes y FODA", date(2026,9,1), date(2026,9,15), "ok"),
  ("Flujo de estados simplificado", date(2026,9,1), date(2026,9,23), "ok"),
  ("Recepción, mensajes y códigos de seguimiento", date(2026,9,24), date(2026,10,13), "ok"),
  ("Nombre MediQs y documentación del sistema", date(2026,10,14), date(2026,11,11), "ok"),
  ("App móvil: portal del paciente · PL04 v1.1", date(2026,11,1), date(2026,11,17), "ok"),
 ]),
 ("Cierre y entrega", [
  ("Correcciones PL04 v1.2 (alertas, sala, login, marco legal)", date(2026,11,18), date(2026,12,19), "ok"),
  ("Ejecución de casos de prueba y revisión final", date(2026,12,14), date(2026,12,20), "ok"),
  ("Despliegue en Render (web, API y base de datos)", date(2026,12,18), date(2026,12,20), "ok"),
  ("Documentación final subida a Drive", date(2026,12,20), date(2026,12,20), "ok"),
  ("Entrega final del proyecto", date(2026,12,21), date(2026,12,21), "pen"),
 ]),
]
COL = {"ok":"#2f8f6b","cur":"#3b9bd1","pen":"#b9c3c6"}
meses = ["Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic"]
def pct(d): return (d-START).days/SPAN*100
rows=""
for fase, tareas in fases:
    rows += f'<div class="g-phase">{fase}</div>'
    for name, a, b, st in tareas:
        rows += (f'<div class="g-row"><div class="g-name">{name}</div><div class="g-track">'
                 f'<div class="g-bar" style="left:{pct(a):.2f}%;width:{max(pct(b)-pct(a),0.8):.2f}%;background:{COL[st]}"></div></div>'
                 f'<div class="g-date">{f"{a:%d/%m}" if a==b else f"{a:%d/%m} – {b:%d/%m}"}</div></div>')
grid = "".join(f'<div class="g-m" style="left:{pct(date(2026+(4+i-1)//12,(4+i-1)%12+1,1)):.2f}%">{m}</div>' for i,m in enumerate(meses))
today = pct(date(2026,12,20))
gantt = f"""<style>
#shot {{ font-size: 7.3pt; line-height: 1.15; background: white; padding: 6px 4px; }}
.g-head, .g-row {{ display: grid; grid-template-columns: 3.3in 1fr 0.8in; align-items: center; }}
.g-head .g-track {{ height: 18px; }}
.g-track {{ position: relative; height: 13px; border-left: 1px solid #d3e7e7; }}
.g-m {{ position: absolute; top: 2px; color: #5b7a80; font-weight: 600; transform: translateX(3px); }}
.g-row {{ border-bottom: 1px solid #eef5f5; }}
.g-name {{ padding: 2px 6px 2px 10px; }}
.g-date {{ color: #5b7a80; padding-left: 6px; font-size: 7pt; }}
.g-bar {{ position: absolute; top: 2px; height: 9px; border-radius: 3px; }}
.g-phase {{ font-weight: 700; color: {TEAL}; padding: 5px 0 2px; border-bottom: 1px solid #d3e7e7; }}
.g-body {{ position: relative; }}
.g-lines .g-today {{ position: absolute; top: 0; bottom: 0; width: 0; border-left: 1.5px dashed #b4233a; }}
.g-lines {{ position: absolute; top: 0; bottom: 0; z-index: 2; left: 3.3in; right: 0.8in; pointer-events: none; }}
.g-lines div {{ position: absolute; top: 0; bottom: 0; border-left: 1px solid #f0f6f6; }}
.legend span {{ display: inline-block; width: 10px; height: 8px; border-radius: 2px; margin: 0 4px 0 12px; vertical-align: middle; }}
</style>
<div id="shot" data-shot="gantt">
 <div class="g-head"><div class="g-name"><b>MediQs — Planificación del Trabajo Final</b></div><div class="g-track">{grid}</div><div></div></div>
 <div class="g-body">
  <div class="g-lines">{"".join(f'<div style="left:{pct(date(2026+(4+i-1)//12,(4+i-1)%12+1,1)):.2f}%"></div>' for i in range(len(meses)))}<div class="g-today" style="left:{today:.2f}%"></div></div>
  {rows}
 </div>
 <p class="legend small muted" style="margin-top:6px"><span style="background:#2f8f6b"></span>Completado<span style="background:#3b9bd1"></span>En curso<span style="background:#b9c3c6"></span>Pendiente<span style="background:none;border-left:1.5px dashed #b4233a;border-radius:0;width:0"></span> Hoy (20/12/2026)</p>
</div>"""
hitos = [
 ("Propuesta PL04 v1.0","13/05/2026","Primera versión de la propuesta"),
 ("Esquema inicial de base de datos","16/06/2026","Migración 20260616024457_init"),
 ("Módulo de cuidado del paciente y notificaciones","29/07/2026","Migración 20260729120000_patient_care_and_notifications"),
 ("Entrega de viabilidad, casos de uso, componentes y FODA","15/09/2026","Carpeta «Mediqus - Tesis»"),
 ("Flujo de estados simplificado","23/09/2026","Migración 20260923120000_simplify_surgery_flow"),
 ("Propuesta PL04 v1.1","17/11/2026","Devolución del profesor"),
 ("Alertas clínicas validadas por el médico · PL04 v1.2","20/12/2026","Migración 20261220120000_clinical_alerts"),
 ("Sistema desplegado en Render","20/12/2026","Web, API y base de datos en Render (mediqs-s71i.onrender.com)"),
 ("Entrega final del proyecto","21/12/2026","Documentación v1.2, sistema desplegado y repositorio"),
]
body = f"""<h1>Diagrama de Gantt</h1>
<p>Planificación del proyecto. Las tareas de diseño y desarrollo se ubicaron según las fechas reales de los
commits y migraciones del repositorio. Todo el trabajo queda cerrado antes de la <b>entrega final del 21/12/2026</b>:
correcciones de la versión 1.2, ejecución de los casos de prueba, despliegue en Render y documentación final.
La generación del APK de Android (perfil ya configurado en <i>eas.json</i>) queda fuera de esta entrega.</p>
<h2 class="pb">Cronograma</h2>
{gantt}
<h2 class="pb">Hitos</h2>
{table(["Hito","Fecha","Evidencia"], hitos)}"""
write("MediQs - Diagrama de Gantt", ficha("MediQs - Diagrama de Gantt", body, landscape=True))

# ======================================================= Marco legal
body = f"""<h1>Marco legal de los datos de salud</h1>
<p>MediQs gestiona información de salud de pacientes, por lo que su diseño tiene que respetar la normativa
argentina sobre datos personales y sobre derechos del paciente. Este documento resume qué exige cada ley y cómo
lo resuelve el sistema en su versión actual.</p>

<h2>Ley 25.326 — Protección de los Datos Personales</h2>
<p>Los datos referidos a la salud son <b>datos sensibles</b> (art. 2). La ley exige que el tratamiento tenga una
finalidad determinada y legítima (art. 4), que se recolecten sólo los datos necesarios, que haya consentimiento
informado del titular (art. 5 y 6), que el responsable adopte medidas de seguridad y confidencialidad (art. 9 y
10) y que el titular pueda acceder, rectificar y suprimir sus datos (art. 14 a 16). Los establecimientos de
salud pueden tratar datos de sus pacientes respetando el secreto profesional (art. 8).</p>
{table(["Exigencia","Cómo la resuelve MediQs"],[
 ("Finalidad y minimización","Sólo se piden los datos necesarios para la atención quirúrgica. La pantalla de la sala de espera muestra <b>únicamente el código de seguimiento</b> (ej. CAT-01), el quirófano o la sala y la etapa: nunca nombre, apellido, DNI ni procedimiento."),
 ("Consentimiento informado","El ítem «Consentimiento firmado» forma parte del checklist preoperatorio y debe estar verificado para que la cirugía avance."),
 ("Seguridad (art. 9)","Contraseñas con hash bcrypt, JWT con vencimiento de 7 días, límite de intentos de inicio de sesión, cabeceras seguras, CORS restringido y HTTPS en el despliegue."),
 ("Confidencialidad (art. 10)","Control de acceso por rol validado en el backend: la recepción no ve la historia clínica; el paciente sólo accede a su propia información; los eventos en tiempo real no llevan datos personales."),
 ("Derecho de acceso (art. 14)","El paciente consulta sus datos, cirugías, controles y mensajes desde la app móvil."),
 ("Rectificación y supresión (art. 16)","El personal autorizado corrige los datos de la ficha; la baja es lógica para no perder la historia clínica que la Ley 26.529 obliga a conservar."),
])}

<h2>Ley 26.529 — Derechos del Paciente, Historia Clínica y Consentimiento Informado</h2>
<p>Reconoce al paciente el derecho a la <b>confidencialidad</b> y a la <b>información sanitaria</b> (art. 2), define la
historia clínica como documento obligatorio, cronológico, foliado y completo (art. 12 y 15), establece su
<b>integridad e inviolabilidad</b> (art. 16 y 18), y le da al paciente la titularidad y el derecho a acceder a ella
(art. 14 y 19). También regula el consentimiento informado (art. 5 a 7).</p>
{table(["Exigencia","Cómo la resuelve MediQs"],[
 ("Historia cronológica y completa","La historia clínica consolidada ordena cirugías, cambios de estado, checklist, controles, síntomas, alertas y mensajes con fecha y hora."),
 ("Integridad y trazabilidad","Cada cambio queda registrado con usuario y fecha: historial de estados, marcas del checklist, controles postoperatorios y validación de alertas por el médico. Los pacientes no se borran físicamente."),
 ("Confidencialidad","Sólo el personal clínico accede a la historia; la pantalla pública no expone datos del paciente."),
 ("Información al paciente","El paciente recibe indicaciones, mensajes de su médico y notificaciones de cada etapa, y consulta su evolución desde su portal."),
 ("Decisión profesional","Las alertas de complicaciones las genera el sistema pero las valida un médico: el sistema no diagnostica ni decide por el profesional."),
])}

<h2>Autenticación del paciente</h2>
<p>El paciente ingresa con el <b>email registrado en su ficha + su DNI</b>, únicamente desde la app móvil; la web es sólo para el personal del hospital.
Es un mecanismo simple, pensado para una persona con nivel tecnológico medio (buyer persona), acompañado de
límite de intentos y sesión con vencimiento. Como mejora prevista fuera del MVP se contempla agregar un código de
verificación enviado por email en el primer ingreso.</p>

<h2>Otras normas relacionadas</h2>
{ul([
 "<b>Ley 27.706</b> — Programa Federal de Historia Clínica Electrónica: marco para la futura interoperabilidad (fuera del alcance del MVP).",
 "<b>Ley 25.506</b> — Firma Digital: aplicable si en el futuro se firma digitalmente el consentimiento (fuera del MVP).",
 "<b>Disposiciones de la Agencia de Acceso a la Información Pública</b>: registro de bases de datos por parte de la institución que adopte el sistema.",
])}"""
write("MediQs - Marco legal", ficha("MediQs - Marco legal", body))
