from comun import *
from textos import VIAB
import re as _re
# Viabilidad completa como sección 4 (factibilidades = subtítulos 4.x)
VIAB_SEC = _re.sub(r'<h2>(.*?)</h2>', r'<h3>\1</h3>', _re.sub(r'<h1>.*?</h1>', '', VIAB))

# Propuesta de Proyecto PL04 v1.2: misma estructura y formato que la v1.1
# (Formulario de Propuesta de Proyecto versión 2018.06, Escuela Da Vinci),
# con las correcciones de la devolución del 17/11 aplicadas.

hist = "<h4 style='font-size:11pt;margin-top:0.4in'>Historial de versiones</h4>" + table(["Versión","Fecha","Cambios"],[
 ("1.0","13/05/2026","Propuesta inicial."),
 ("1.1","17/11/2026","Amplía el alcance (web, app del paciente y pantalla para familiares), completa la tecnología y compara cuatro competidores."),
 ("1.2","20/12/2026","Correcciones de la devolución: nombre único MediQs; tiempo real unificado en Socket.IO; qué muestra la pantalla de la sala (código de seguimiento) y cómo se autentica el paciente; marco legal (leyes 25.326 y 26.529); quién valida las alertas postoperatorias; MVP acotado; viabilidad reescrita; RF/RNF, DER, clases y Gantt agregados y subidos también como archivos."),
], "ids")

def bt(t): return f'<p style="margin:12pt 0 4pt"><b>{t}</b></p>'

tec = """<table class="tec"><tbody>
<tr><td rowspan="2"><b>Lenguaje de programación</b></td><td>Web / Aplicación de escritorio</td><td>TypeScript</td></tr>
<tr><td>Aplicación mobile</td><td>TypeScript</td></tr>
<tr><td colspan="2"><b>Frameworks</b></td><td>React + Vite + Tailwind CSS (aplicación web), React Native + Expo (aplicación mobile), Express.js sobre Node.js (servidor)</td></tr>
<tr><td colspan="2"><b>Base de datos</b></td><td>PostgreSQL</td></tr>
<tr><td colspan="2"><b>Sistema operativo</b></td><td>Windows 11 (desarrollo), Linux (servidor en Render), Android (aplicación mobile)</td></tr>
<tr><td colspan="2"><b>API de autenticación</b></td><td>JSON Web Token (JWT). Personal: email y contraseña. Paciente: email y DNI</td></tr>
<tr><td colspan="2"><b>Otras APIS</b></td><td>Socket.IO (actualizaciones en tiempo real), Firebase Cloud Messaging (notificaciones push), Brevo (envío de emails)</td></tr>
<tr><td colspan="2"><b>ORM</b></td><td>Prisma ORM</td></tr>
<tr><td colspan="2"><b>Despliegue</b></td><td>Render: un servicio web (API REST, Socket.IO y aplicación web) y una base PostgreSQL administrada</td></tr>
</tbody></table>
<style>table.tec{width:88%;margin:8pt auto 12pt} table.tec td:nth-child(1){width:24%}</style>"""

body = f"""<h1>Propuesta de Proyecto</h1>

<h2>Introducción</h2>
<p>Las clínicas privadas especializadas tienen varias dificultades para gestionar y seguir el proceso quirúrgico.
Hoy gran parte de la comunicación entre pacientes, familiares y personal médico depende de llamadas telefónicas,
registros manuales o información repartida en distintos lugares, lo que genera demoras, falta de visibilidad y una
mala experiencia para todos los involucrados.</p>
<p>Además, los pacientes suelen llegar a la cirugía con dudas y vuelven a su casa con poco seguimiento posterior.
Los familiares, por su parte, no tienen forma de saber en qué etapa está la intervención, lo que aumenta la ansiedad
y los lleva a consultar una y otra vez al personal de la institución.</p>
<p>Estos problemas afectan tanto la calidad del servicio como la eficiencia de la clínica. En este contexto surge
<b>MediQs (Sistema de Seguimiento de Cirugías Especializadas)</b>, una solución que centraliza la información, mejora
la comunicación y acompaña al paciente en todas las etapas del proceso quirúrgico.</p>

<h3>Objetivo del Documento</h3>
<p>Este documento define la solución propuesta para los problemas detectados en la gestión y el seguimiento
quirúrgico de clínicas privadas especializadas. También establece el alcance del proyecto MediQs, su tecnología, el
marco legal que debe respetar y su planificación. El proyecto se desarrolla durante el Seminario de Sistemas de la
carrera Analista de Sistemas de la Escuela Da Vinci.</p>

<h3>Descripción del equipo</h3>
<p><b>Integrante:</b> Nicolas Gabriel Escolar</p>
<p><b>Experiencia y conocimientos sobre la temática y la tecnología relacionada con el proyecto:</b><br>
Tiene conocimientos de análisis y desarrollo de sistemas, relevamiento de requerimientos, modelado de procesos y
gestión de proyectos de software. Tiene experiencia en desarrollo web con React en el frontend y Node.js en el
backend, y en bases de datos relacionales como PostgreSQL. También trabajó con integración de APIs, desarrollo de
aplicaciones móviles con React Native y control de versiones con Git y GitHub.</p>
<p><b>Necesidades requeridas de capacitación:</b><br>
Profundizar en arquitecturas para sistemas de salud, comunicación en tiempo real con <b>Socket.IO</b>, notificaciones
móviles con Firebase Cloud Messaging, seguridad y protección de datos aplicadas a sistemas médicos, y despliegue en
entornos productivos (Render).</p>

<h2>Descripción del Proyecto</h2>
<h3>Nombre</h3>
<p><b>MediQs (Sistema de Seguimiento de Cirugías Especializadas)</b>. Es el único nombre del proyecto: se usa en la
documentación, en el código y en las pantallas del sistema.</p>

<h3>Alcance</h3>
{bt("Funcionalidades de la aplicación Web o Desktop y Mobile")}
<p>El proyecto consiste en una plataforma formada por una aplicación web, una aplicación móvil y una pantalla
informativa para la sala de espera, pensada para seguir de forma completa a los pacientes de cirugías programadas en
clínicas privadas especializadas.</p>
<p>La solución permite gestionar y monitorear todas las etapas del proceso quirúrgico, desde la preparación previa
hasta el seguimiento postoperatorio, y facilita la comunicación entre pacientes, familiares y personal médico.</p>

{bt("Funcionalidades de la Aplicación Web")}
<p>La aplicación web está destinada al personal de la clínica (administrador, jefe de quirófano, médico, enfermero,
recepcionista y administrativo). Lo que cada uno puede ver o hacer depende de los permisos de su rol. Sus
funcionalidades son:</p>
{ul(["Gestión de pacientes.","Gestión de turnos quirúrgicos y de quirófanos.",
 "Registro y administración de cirugías programadas, cada una con su código de seguimiento (por ejemplo CAT-01).",
 "Cambio de estado de la cirugía: <b>Programada → En quirófano → Esperando en sala → Postoperatorio → Alta</b>. Una cirugía sólo puede pasar a <b>Cancelada</b> mientras está programada.",
 "Checklist preoperatorio obligatorio: la cirugía no avanza hasta completarlo.",
 "Actualización de estados en tiempo real.","Tablero del día con todas las cirugías y su estado.",
 "Gestión de usuarios y roles.","Historia clínica del paciente.","Seguimiento postoperatorio (controles del equipo).",
 "Alertas de posibles complicaciones, que valida el médico.","Mensajes al paciente y respuesta a sus consultas."])}

{bt("Funcionalidades de la Aplicación Mobile")}
<p>La aplicación móvil está orientada a los pacientes y permite:</p>
{ul(["Recibir instrucciones preoperatorias.","Ver la información de su cirugía y su estado actual.",
 "Recibir recordatorios automáticos con notificaciones push (48 y 24 horas antes).","Ver el checklist de preparación quirúrgica y marcar lo que ya hizo.",
 "Registrar síntomas durante el postoperatorio.","Leer los mensajes y recomendaciones del médico.",
 "Enviar consultas a recepción.","Consultar la pantalla de la sala de espera buscando un código de seguimiento, sin iniciar sesión."])}

{bt("Pantalla Informativa para Familiares")}
<p>En la sala de espera hay una pantalla donde los familiares ven en tiempo real la etapa de cada cirugía del día.
La pantalla muestra el <b>código de seguimiento</b> y nunca el nombre del paciente. El detalle está en el punto
«Pantalla de la sala de espera».</p>

{bt("Entradas del Sistema")}
{ul(["Datos de pacientes.","Datos de cirugías, turnos y quirófanos.","Estados del proceso quirúrgico.","Checklist preoperatorio.",
 "Síntomas postoperatorios y controles del equipo.","Validación de alertas por parte del médico.","Mensajes y consultas.","Información administrativa y médica."])}

{bt("Salidas del Sistema")}
{ul(["Notificaciones push y emails automáticos.","Alertas de posibles complicaciones para el médico.","Actualización en tiempo real de los estados quirúrgicos.",
 "Historia clínica del paciente.","Pantalla de la sala de espera con códigos de seguimiento.","Tablero del día para el personal médico y administrativo."])}

{table(["Nombre de la funcionalidad","Descripción de la funcionalidad","Tipificación de la funcionalidad (*ABM, reporte, lógica de negocio)","Aplica a Web, Mobile o ambas"],[
 ("Gestión de Pacientes","Permite registrar, modificar, consultar y dar de baja pacientes del sistema.","ABM","Web"),
 ("Gestión de Cirugías","Permite crear y administrar cirugías programadas asociadas a pacientes, con su código de seguimiento.","ABM","Web"),
 ("Gestión de Turnos y Quirófanos","Administración de fechas, horarios y quirófanos de las intervenciones.","ABM","Web"),
 ("Gestión de Usuarios","Administración de usuarios, roles y permisos del sistema.","ABM","Web"),
 ("Checklist Preoperatorio","Verifica que el paciente cumplió los requisitos previos; sin checklist completo la cirugía no avanza.","Lógica de Negocio","Web y Mobile"),
 ("Envío de Instrucciones","Envía al paciente las indicaciones preoperatorias por email y en la app.","Lógica de Negocio","Web y Mobile"),
 ("Notificaciones Automáticas","Envía recordatorios, cambios de estado e información relevante por push y email.","Lógica de Negocio","Web y Mobile"),
 ("Actualización de Estado de Cirugía","Permite cambiar la etapa de la cirugía siguiendo el flujo de estados permitido.","Lógica de Negocio","Web"),
 ("Seguimiento en Tiempo Real","Sincroniza y muestra al instante los cambios de estado (Socket.IO).","Lógica de Negocio","Ambas"),
 ("Pantalla Informativa para Familiares","Muestra el código de seguimiento, la ubicación y la etapa de cada cirugía del día.","Reporte","Ambas"),
 ("Registro de Síntomas Postoperatorios","Permite al paciente registrar síntomas y nivel de dolor después de la cirugía.","ABM","Mobile y Web (portal del paciente)"),
 ("Seguimiento Postoperatorio","Permite al personal cargar controles y consultar la evolución del paciente.","Lógica de Negocio","Web"),
 ("Generación y Validación de Alertas","Detecta posibles complicaciones según los síntomas o controles; el médico confirma o descarta la alerta.","Lógica de Negocio","Ambas"),
 ("Mensajes y Consultas","Mensajes del médico al paciente y consultas del paciente a recepción.","Lógica de Negocio","Ambas"),
 ("Historia Clínica del Paciente","Consulta de cirugías, controles, síntomas y alertas del paciente en orden cronológico.","Reporte","Web"),
 ("Tablero de Cirugías","Vista general de las cirugías del día y sus estados actuales.","Reporte","Web"),
])}
<p class="small">* Por cada funcionalidad mencionada anteriormente identificar si la misma corresponde a reportes, lógica de negocio o Altas Bajas y/o Modificaciones.</p>

<h3>Tecnología</h3>
{tec}
<p>Para el tiempo real se usa <b>únicamente Socket.IO</b>, integrado en el mismo servidor Express: lo usan el panel del personal, la pantalla de la sala de espera y el portal del paciente.</p>

<h3>Necesidades a satisfacer / Oportunidad a ofrecer</h3>
<p>Muchas clínicas privadas especializadas tienen problemas para seguir al paciente durante las etapas
preoperatoria, intraoperatoria y postoperatoria. La información suele estar repartida en distintos medios, lo que
genera falta de coordinación, estados que no se actualizan a tiempo y una mala experiencia para pacientes y
familiares.</p>
<p>Además, los familiares no tienen información en tiempo real sobre la cirugía, lo que aumenta la incertidumbre y
las consultas constantes al personal.</p>
<p>MediQs es una oportunidad para digitalizar y centralizar la gestión del proceso quirúrgico, con seguimiento
continuo, notificaciones automáticas y estados visibles en tiempo real, mejorando la comunicación y ordenando los
procesos internos de la institución.</p>

<h3>Beneficios esperados</h3>
<p>Con MediQs la información de los pacientes y de las cirugías queda en una sola plataforma, organizada y disponible
para el personal autorizado según su rol. La comunicación entre la clínica, los pacientes y sus familiares mejora
gracias a las notificaciones automáticas y a las actualizaciones en tiempo real.</p>
<p>Uno de los principales beneficios es bajar la incertidumbre de los familiares durante la cirugía, ya que pueden
seguir la etapa en la pantalla de la sala con el código de seguimiento. Esto también reduce las consultas al
personal, que puede dedicarse a tareas de mayor valor.</p>
<p>El sistema también facilita el seguimiento postoperatorio con el registro de síntomas y las alertas de posibles
complicaciones, que llegan al médico para que las revise. Así los problemas se detectan antes y el paciente recibe
una mejor atención.</p>
<p>Por último, MediQs aporta eficiencia, trazabilidad (queda registrado quién hizo cada cambio y cuándo) y una gestión
más ordenada del proceso quirúrgico, con beneficios para la institución y para todas las personas involucradas.</p>

<h3>Investigación de mercado</h3>
<p>El software está dirigido al sector de la salud privada, en especial a clínicas especializadas, centros
quirúrgicos ambulatorios e instituciones que realizan muchas cirugías programadas. En este mercado crece la
necesidad de digitalizar procesos y de mejorar la comunicación entre pacientes, familiares y profesionales. Muchas
instituciones usan sistemas de gestión administrativa o clínica general, pero pocos siguen al paciente durante todo
el proceso quirúrgico. Los pacientes, a su vez, piden información más accesible y canales de comunicación más
simples.</p>
<p>MediQs aprovecha esta oportunidad con una plataforma que integra preparación preoperatoria, estados de la cirugía
en tiempo real, información para familiares y seguimiento postoperatorio en una sola solución.</p>
{table(["Nombre de la aplicación del mercado","Funcionalidad de la aplicación presente en el mercado","Funcionalidad aplicación propuesta","Justificación de las diferencias entre las funcionalidades"],[
 ("Walkway","Seguimiento básico del paciente y gestión de tratamientos.","Seguimiento completo preoperatorio, intraoperatorio y postoperatorio.","MediQs incorpora el proceso quirúrgico completo y no sólo el seguimiento general del paciente."),
 ("AgendaPro","Gestión de turnos y administración de pacientes.","Gestión de cirugías, seguimiento en tiempo real y comunicación automatizada.","AgendaPro se enfoca en la administración de turnos; MediQs suma el seguimiento especializado de la cirugía."),
 ("GNU Health","Gestión hospitalaria integral e historial clínico.","Gestión quirúrgica especializada con pantalla para familiares.","MediQs se enfoca en la experiencia quirúrgica y en la comunicación en tiempo real, y es más simple de adoptar para una clínica chica."),
 ("Torin","Monitoreo y control de quirófanos.","Seguimiento integral del paciente y estados visibles para familiares.","Torin está orientado al control interno del quirófano; MediQs también contempla al paciente y a sus familiares."),
])}

<h3>Pantalla de la sala de espera: qué muestra</h3>
<p>La pantalla muestra el <b>código de seguimiento</b> de cada cirugía y <b>no el nombre del paciente</b>. El código tiene
tres letras del procedimiento y un número (por ejemplo <b>CAT-01</b>) y se le entrega al familiar en el comprobante de
ingreso. Por cada cirugía del día se ve:</p>
{table(["Dato","Ejemplo"],[("Código de seguimiento","CAT-01"),("Ubicación","Quirófano 2 o «Sala 3»"),("Etapa","En espera de ingreso · Cirugía en curso · En recuperación")])}
<p>Nunca se muestran nombre, apellido, DNI ni procedimiento. Cuando el paciente pasa a postoperatorio, recibe el alta o
la cirugía se cancela, la fila desaparece. Se eligió el código porque cualquier persona en la sala puede ver la
pantalla, y así se cumple la minimización de datos de la Ley 25.326 y la confidencialidad de la Ley 26.529. La misma
vista está en la app, sin iniciar sesión, con un buscador por código.</p>

<h3>Autenticación del paciente</h3>
<p>El paciente ingresa con el <b>email registrado en su ficha y su DNI</b>, tanto en la app como en la web (opción «Soy
paciente»). Se eligió así para que no tenga que recordar una contraseña. En el primer ingreso el sistema le crea su
cuenta con rol paciente, vinculada a su ficha. Medidas de seguridad:</p>
{ul(["Mensaje de error genérico, que no revela si el email o el DNI existen.","Límite de 10 intentos de ingreso cada 15 minutos.",
 "Sesión JWT de 7 días, guardada en el almacenamiento seguro del celular.","Acceso únicamente a su propia información."])}
<p>El personal de la clínica, en cambio, ingresa con email y contraseña creados por el administrador.</p>

<h3>Alertas de complicaciones postoperatorias: quién las valida</h3>
<p>El sistema <b>genera</b> la alerta y el <b>médico la valida</b>. La alerta se genera cuando el paciente reporta dolor de 8
o más sobre 10, fiebre o sangrado, o cuando un control postoperatorio queda «con complicaciones». Nace como pendiente
y aparece en la pantalla Alertas y en la historia clínica, con aviso en tiempo real.</p>
<p>Sólo el rol médico puede validarla: la <b>confirma</b> (hace falta intervenir: llamar al paciente, adelantar el
control o indicar una consulta) o la <b>descarta</b>, y en los dos casos escribe una observación. Queda registrado qué
médico la validó y cuándo. El resto del personal la ve pero no puede validarla. El sistema no diagnostica: sólo
avisa.</p>

<h3>MVP</h3>
<p>Al ser un proyecto de una sola persona, el MVP queda cerrado en lo siguiente. Todo lo que está en la columna
derecha queda como trabajo futuro y no forma parte de la entrega del 21/12/2026.</p>
{table(["Dentro del MVP","Fuera del MVP (trabajo futuro)"],[
 ("Gestión de pacientes, cirugías, turnos y quirófanos","Recordatorios de medicación y control de adherencia"),
 ("Estados en tiempo real con checklist obligatorio","Exportación de la historia clínica en PDF"),
 ("Pantalla de sala con código de seguimiento","Reportes y métricas de gestión"),
 ("Portal del paciente (web y app) con registro de síntomas","Integración con obras sociales y sistemas hospitalarios"),
 ("Alertas de complicaciones validadas por el médico","Cobro de suscripciones"),
 ("Notificaciones push y emails; mensajes y consultas","Firma digital del consentimiento y varias sedes por institución"),
])}

<h2>Marco Legal</h2>
<p>MediQs trata datos de salud, que la <b>Ley 25.326</b> de Protección de los Datos Personales considera datos sensibles,
y maneja información de la historia clínica alcanzada por la <b>Ley 26.529</b> de Derechos del Paciente, Historia Clínica
y Consentimiento Informado.</p>
{table(["Exigencia","Cómo la cumple MediQs"],[
 ("Minimización y confidencialidad","La pantalla pública sólo muestra el código de seguimiento."),
 ("Seguridad de los datos (Ley 25.326, art. 9)","Acceso por rol, contraseñas con hash, sesiones con vencimiento, HTTPS y límite de intentos de ingreso."),
 ("Integridad y trazabilidad de la historia clínica (Ley 26.529)","Cada cambio de estado, control y validación de alerta guarda usuario y fecha; las bajas son lógicas."),
 ("Derecho de acceso del titular","El paciente ve su propia información en el portal web y en la app."),
 ("Consentimiento informado","El consentimiento firmado es un ítem obligatorio del checklist preoperatorio."),
])}
<p>El detalle está en el documento «MediQs - Marco legal».</p>

<h2>Análisis de Viabilidad</h2>
<p>Se evaluó la viabilidad del proyecto en cinco aspectos: técnico, operativo, temporal, financiero y legal. El mismo
análisis está también en el documento «MediQs - Analisis de Viabilidad». El sistema ya está desplegado en Render
(https://mediqs-s71i.onrender.com).</p>
{fig("viabilidad.png","Figura 1. Resumen del análisis de viabilidad.", width="96%")}
{VIAB_SEC}

<h2>Requisitos, Modelos y Planificación</h2>
<p>Los siguientes entregables forman parte de esta propuesta. Los cuadros de análisis (buyer persona, benchmarking y SCAMPER) y los diagramas están incluidos abajo y además se suben
como archivos independientes (PDF, y PNG/SVG en la carpeta <i>Diagramas</i>).</p>
{table(["Entregable","Archivo"],[
 ("Buyer persona","buyer_persona.png"),
 ("Benchmarking","benchmarking.png"),
 ("SCAMPER","scamper.png"),
 ("Análisis de viabilidad","MediQs - Analisis de Viabilidad.pdf · viabilidad.png"),
 ("Requisitos funcionales y no funcionales","MediQs - Requisitos funcionales y no funcionales.pdf"),
 ("Casos de uso","MediQs - Casos de uso.pdf · casos_de_uso.png"),
 ("DER","MediQs - DER.pdf · der.png"),
 ("Diagrama de clases","MediQs - Diagrama de clases.pdf · clases.png"),
 ("Diagrama de componentes","MediQs - Diagrama de componentes.pdf · componentes.png"),
 ("Diseño de arquitectura","MediQs - Diseño de arquitectura.pdf · arquitectura.png · capas.png"),
 ("Diagrama de estados de la cirugía","estados.png"),
 ("Diagrama de Gantt","MediQs - Diagrama de Gantt.pdf · gantt.png"),
 ("FODA, mapa de empatía y marco legal","PDF con el mismo nombre · foda.png · mapa_empatia.png"),
], "ids")}
<h3>Buyer persona</h3>
{fig("buyer_persona.png","Figura 2. Buyer persona: paciente y director médico.", width="96%")}
<h3>Benchmarking</h3>
{fig("benchmarking.png","Figura 3. Cuadro de benchmarking de MediQs frente al mercado.", width="96%")}
{table(["Aplicación","Seguimiento del paciente","Estados en tiempo real","Información para familiares","Proceso quirúrgico completo","Enfoque principal"],[
 ("Walkway","Sí","Parcial","No","No","Seguimiento del paciente y tratamientos"),
 ("AgendaPro","Parcial","No","No","No","Turnos y administración"),
 ("GNU Health","Sí","No","No","No","Gestión hospitalaria general"),
 ("Torin","No","Sí","No","No","Control interno del quirófano"),
 ("<b>MediQs</b>","<b>Sí</b>","<b>Sí (Socket.IO)</b>","<b>Sí (pantalla con código)</b>","<b>Sí</b>","<b>Seguimiento quirúrgico integral</b>"),
])}
<h3>SCAMPER</h3>
{fig("scamper.png","Figura 4. SCAMPER aplicado a MediQs.", width="96%")}
<h3>Estados de la cirugía</h3>
{fig("estados.png","Figura 5. Estados de una cirugía.", width="92%")}
<h3>Casos de uso</h3>
{fig("casos_de_uso.png","Figura 6. Diagrama de casos de uso.", width="88%")}
<h3>DER</h3>
{fig("der.png","Figura 7. Diagrama entidad-relación.")}
<h3>Diagrama de clases</h3>
{fig("clases.png","Figura 8. Diagrama de clases.")}
<h3>Diagrama de componentes</h3>
{fig("componentes.png","Figura 9. Diagrama de componentes.", width="85%")}
<h3>Arquitectura</h3>
{fig("arquitectura.png","Figura 10. Arquitectura y despliegue.")}
<h3>Diagrama de Gantt</h3>
{fig("gantt.png","Figura 11. Diagrama de Gantt (entrega final: 21/12/2026).")}
"""
write("MediQs - Propuesta de Proyecto PL04 v1.2", ficha("MediQs - Propuesta de Proyecto PL04 v1.2", body,
      header="Propuesta de Proyecto", form="Formulario de Propuesta de Proyecto versión 2018.06",
      cover_kind="Propuesta de Proyecto", hist=hist))
