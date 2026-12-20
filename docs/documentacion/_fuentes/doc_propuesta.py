from comun import *

cover = f"""
<table style="margin-bottom:22px"><tbody><tr>
<td style="width:50%"><b>Escuela Da Vinci</b><br>Carrera Analista de Sistemas</td>
<td><b>Propuesta de Proyecto (PL04)</b><br>Seminario de Sistemas — Trabajo Final de Carrera</td></tr></tbody></table>
<h1 style="font-size:26pt;margin-top:30px">MediQs</h1>
<p style="font-size:12pt;color:#5b7a80;margin-top:-4px">Sistema de Seguimiento de Cirugías Especializadas</p>
<p><b>Autor:</b> Nicolás Gabriel Escolar<br><b>Versión:</b> 1.2 — 20/12/2026</p>
<h3>Historial de versiones</h3>
{table(["Versión","Fecha","Cambios"],[
 ("1.0","13/05/2026","Propuesta inicial (nombre provisorio SSC)."),
 ("1.1","17/11/2026","Amplía el alcance (web, app del paciente y pantalla para familiares), completa la tecnología y compara cuatro competidores."),
 ("1.2","20/12/2026","Correcciones de la devolución: nombre único <b>MediQs</b>; tiempo real unificado en <b>Socket.IO</b>; definición de la pantalla de sala (código de seguimiento) y de la autenticación del paciente; marco legal (leyes 25.326 y 26.529); validación médica de las alertas; MVP acotado; viabilidad reescrita; RF/RNF, DER, clases y Gantt agregados y subidos también como archivos."),
], "ids")}
<h3>Índice</h3>
<ol class="small">
<li>Introducción (objetivo, equipo, mapa de empatía, buyer persona, entrevista)</li>
<li>Análisis del contexto (benchmark, competencia, cuadro comparativo)</li>
<li>Exploración de ideas</li><li>SCAMPER</li><li>Validación de la propuesta (viabilidad y reflexión)</li>
<li>Documento de alcance (idea, flujo, roles, pantalla de sala, autenticación, alertas)</li>
<li>Tecnologías y APIs</li><li>Alcance del proyecto y MVP</li><li>Marco legal</li>
<li>Requisitos, modelos y planificación (RF/RNF, casos de uso, DER, clases, componentes, arquitectura, Gantt)</li>
</ol>
<div class="pb"></div>"""

body = cover + f"""
<h2>1. Introducción</h2>
<p>En las clínicas privadas, sobre todo en las especializadas (por ejemplo, oftalmológicas), el proceso quirúrgico
se sigue con papel, llamados y mensajes sueltos. Eso trae varios problemas: no hay un seguimiento continuo del
paciente antes y después de la cirugía, la comunicación entre el equipo y el paciente es escasa, el control
postoperatorio depende de que el paciente llame y, durante la operación, los familiares no saben qué está
pasando y tienen que preguntar una y otra vez al personal.</p>
<p>Esto afecta la experiencia del paciente y de su familia, la eficiencia del personal y, lo más importante, la
detección a tiempo de complicaciones. MediQs nace para ordenar ese circuito en un solo sistema.</p>

<h3>1.1 Objetivo del documento</h3>
<p>Definir la problemática y la solución propuesta para el proyecto MediQs, que se desarrolla durante el Seminario
de la carrera Analista de Sistemas en la Escuela Da Vinci, junto con su alcance, tecnología, marco legal y
planificación.</p>

<h3>1.2 Descripción del equipo</h3>
<p><b>Integrante:</b> Nicolás Gabriel Escolar.</p>
<p><b>Experiencia:</b> desarrollo full stack con React, Node.js, Express, PostgreSQL y React Native; APIs REST,
autenticación con JWT y sistemas administrativos.</p>
<p><b>Necesidades de capacitación:</b> seguridad y protección de datos aplicadas a sistemas de salud; comunicación en
tiempo real con <b>Socket.IO</b>; notificaciones push con Firebase Cloud Messaging; despliegue en la nube (Render);
diseño de interfaces accesibles.</p>

<h3>1.3 Mapa de empatía</h3>
<p>Se construyó desde la mirada del familiar que espera en la sala (ver archivo «MediQs - Mapa de Empatia»).
Piensa y siente ansiedad por no saber cómo evoluciona la cirugía; oye comentarios de otros familiares y llamados
por altavoz; ve una sala sin información clara y personal ocupado; pregunta varias veces en recepción. Le duele la
incertidumbre y aspira a seguir el avance en vivo, buscando el código de seguimiento de su familiar en la pantalla
de la sala, sin depender de un aviso verbal.</p>

<h3>1.4 Buyer persona</h3>
{spec([("Nombre","Laura Gómez, 42 años, empleada administrativa. Nivel tecnológico medio."),
 ("Contexto","Paciente que debe someterse a una cirugía programada. Busca información clara, acompañamiento y seguridad durante todo el proceso. No se lleva muy bien con la tecnología."),
 ("Objetivos","Comprender el proceso quirúrgico, seguir correctamente las indicaciones, reducir la ansiedad y saber en qué etapa está su cirugía."),
 ("Problemas","Falta de información clara, incertidumbre durante la cirugía, dificultad para seguir indicaciones y escaso seguimiento posterior."),
 ("Necesidades","Recordatorios automáticos, seguimiento continuo, aviso al médico ante posibles complicaciones y acceso simple (email + DNI, sin contraseñas que recordar).")])}

<h3>1.5 Entrevista a la jefa de quirófano</h3>
<p><b>Objetivo:</b> comprender las problemáticas actuales en la gestión y el seguimiento del proceso quirúrgico.</p>
{spec([("¿Cuáles son las principales dificultades?","La falta de un sistema centralizado para ver el estado de cada paciente en tiempo real. Dependemos de la comunicación verbal o de registros manuales, lo que genera demoras y errores, y el seguimiento postoperatorio no es constante."),
 ("¿Cómo es la comunicación con pacientes y familiares?","Limitada: presencial o telefónica. Los familiares no tienen información en tiempo real, lo que genera ansiedad y muchas consultas al personal."),
 ("¿Qué funcionalidades considera clave?","Ver el estado de las cirugías en tiempo real, una pantalla informativa en la sala de espera, notificaciones automáticas al paciente, registro digital del seguimiento postoperatorio y alertas ante posibles complicaciones que lleguen al médico.")])}

<h2>2. Análisis del contexto</h2>
<h3>2.1 Benchmark del sector</h3>
{table(["Sistema","Seguimiento del paciente","Tiempo real","Familiares","Enfoque"],[
 ("Walkway","Sí","Limitado","No","Paciente"),("AgendaPro","Básico","No","No","Gestión de turnos"),
 ("GNU Health","Sí","No","No","Hospital general"),("Torin","No","Sí","No","Quirófano"),
 ("<b>MediQs</b>","<b>Completo (pre, intra y post)</b>","<b>Sí (Socket.IO)</b>","<b>Sí, pantalla de sala con código</b>","<b>Integral quirúrgico</b>")])}
<h3>2.2 Análisis de competencia</h3>
<p>Las herramientas que usan hoy las clínicas se concentran en una sola parte del problema: AgendaPro resuelve
turnos y administración, GNU Health es un sistema hospitalario general (amplio pero complejo para una clínica
chica), Torin controla el quirófano por dentro y Walkway acompaña al paciente sin información en tiempo real.
Ninguna une las etapas pre, intra y postoperatoria ni incluye a los familiares.</p>
<p>MediQs apunta a clínicas privadas especializadas y centros quirúrgicos ambulatorios con muchas cirugías
programadas. Sus usuarios directos son jefes de quirófano, médicos, enfermeros, recepcionistas, administrativos,
pacientes y familiares. Su diferencial es combinar seguimiento completo del paciente, estados en tiempo real,
comunicación automática y una pantalla de sala que informa sin exponer datos personales.</p>
<h3>2.3 Cuadro comparativo</h3>
{table(["Aplicación del mercado","Funcionalidad presente","Funcionalidad de MediQs","Justificación de la diferencia"],[
 ("Walkway","Seguimiento de pacientes","Seguimiento integral + tiempo real","MediQs suma comunicación con familiares y alertas validadas por el médico."),
 ("AgendaPro","Gestión administrativa y turnos","Gestión quirúrgica especializada","MediQs se enfoca en el proceso quirúrgico, no sólo en la agenda."),
 ("GNU Health","Gestión hospitalaria general","Seguimiento quirúrgico integral","MediQs es más simple de adoptar y prioriza la experiencia del paciente y el tiempo real."),
 ("Torin","Monitoreo de quirófano","Monitoreo + seguimiento postoperatorio","MediQs cubre todas las etapas, incluido el postoperatorio en el hogar.")])}

<h2>3. Exploración de ideas</h2>
<h3>3.1 Brainstorming</h3>
{ul(["App de seguimiento completo del paciente (pre, durante y post cirugía).","Checklist preoperatorio con validación del personal.","Recordatorios automáticos.","Registro diario de síntomas.","Alertas ante posibles complicaciones, revisadas por el médico.","Estado de la cirugía en tiempo real (Socket.IO).","Pantalla en la sala de espera con el código de seguimiento y la etapa de cada cirugía.","Notificaciones al paciente (Firebase Cloud Messaging).","Panel web para el equipo con control de pacientes.","Control de adherencia a la medicación (futuro)."])}
<h3>3.2 Selección de idea</h3>
<p>Un sistema web y móvil para gestionar y seguir el proceso quirúrgico completo del paciente (preoperatorio, día
de la cirugía y postoperatorio), con una pantalla en la sala de espera donde los familiares siguen en tiempo real
la etapa de la cirugía mediante un código de seguimiento.</p>

<h2>4. SCAMPER</h2>
{table(["Técnica","Aplicación en MediQs"],[
 ("S — Sustituir","Llamados y mensajes por notificaciones automáticas y por la pantalla de la sala."),
 ("C — Combinar","Seguimiento médico con acompañamiento al paciente y a sus familiares."),
 ("A — Adaptar","Las apps de seguimiento continuo de salud, llevadas al contexto quirúrgico."),
 ("M — Modificar","Lenguaje y diseño accesibles; acceso del paciente con email + DNI."),
 ("P — Proponer otro uso","Usar los datos para organizar mejor el día del quirófano (tablero, demoras)."),
 ("E — Eliminar","Procesos manuales en papel y consultas repetidas en recepción."),
 ("R — Reorganizar","El sistema guía al paciente y avisa al médico sólo cuando detecta una posible complicación.")], "ids")}

<h2>5. Validación de la propuesta</h2>
<h3>5.1 Viabilidad</h3>
<p>El proyecto es viable en lo técnico, operativo, temporal, financiero y legal; el análisis completo está en el
archivo «MediQs - Analisis de Viabilidad». En pocas palabras: uso tecnologías que ya domino y que son gratuitas;
lo nuevo que tuve que aprender (tiempo real, push y seguridad de datos de salud) ya está funcionando; la clínica no
necesita equipamiento especial; el mayor riesgo es el tamaño del alcance para una sola persona, y por eso el MVP
está cerrado y lo demás quedó documentado como trabajo futuro.</p>
<h3>5.2 Reflexión</h3>
<p>El análisis muestra que el problema principal no es médico sino de información y comunicación. MediQs lo
ataca centralizando los datos, automatizando avisos y siguiendo al paciente después de la cirugía. Incluir a los
familiares con una pantalla en la sala, en lugar de una app más, simplifica el acceso, baja la ansiedad y reduce
las consultas al personal, sin exponer datos del paciente.</p>

<h2>6. Documento de alcance</h2>
<h3>6.1 Idea central</h3>
<p>Sistema web y móvil para gestionar y seguir el proceso quirúrgico completo del paciente, complementado con una
pantalla informativa en la sala de espera para los familiares.</p>
<h3>6.2 Flujo del sistema</h3>
{table(["Etapa","Qué pasa en MediQs"],[
 ("Preoperatorio","Se carga al paciente y se programa la cirugía (se genera su código de seguimiento, ej. CAT-01). El paciente recibe email de confirmación con indicaciones y recordatorios 48 h y 24 h antes. El personal completa el checklist preoperatorio (ayuno, estudios, consentimiento firmado, etc.) y el paciente puede marcar «Lo hice» desde la app."),
 ("Día de la cirugía","Estados: <b>programada → en quirófano → esperando en sala (N) → postoperatorio → alta</b> (cancelada sólo desde programada). No se puede avanzar sin el checklist completo. Cada cambio se registra con usuario y hora y se ve al instante en el panel, en la pantalla de la sala y en el celular del paciente."),
 ("Postoperatorio","El paciente registra síntomas y nivel de dolor; el equipo carga controles. Si el paciente reporta dolor ≥ 8/10, fiebre o sangrado, o un control queda con complicaciones, se genera una alerta que <b>valida el médico</b>.")])}
{fig("estados.png","Figura 1. Estados de una cirugía.", width="92%")}
<h3>6.3 Roles del sistema</h3>
{table(["Rol","Qué hace"],[
 ("Administrador","Gestiona usuarios y roles; tiene acceso a la gestión administrativa."),
 ("Jefe/a de quirófano","Coordina el quirófano: programa cirugías, cambia estados, configura el checklist y carga controles."),
 ("Médico/a","Consulta la historia clínica, carga controles, envía mensajes al paciente y <b>valida las alertas de complicaciones</b>."),
 ("Enfermero/a","Cambia estados, marca el checklist y carga controles."),
 ("Recepcionista","Registra pacientes y responde las consultas que envían desde la app. No ve la historia clínica."),
 ("Administrativo/a","Gestiona pacientes, turnos, cirugías y quirófanos."),
 ("Paciente","Ve su cirugía, su checklist, indicaciones y mensajes; registra síntomas; envía consultas."),
 ("Familiar","No tiene cuenta: sigue la cirugía en la pantalla de la sala con el código de seguimiento.")], "ids")}

<h3>6.4 Pantalla de la sala de espera: qué muestra</h3>
<p><b>Definición:</b> la pantalla muestra el <b>código de seguimiento</b> de cada cirugía, <b>no el nombre del paciente</b>.
El código (tres letras del procedimiento y un número, por ejemplo <b>CAT-01</b>) se le entrega impreso al familiar
en el comprobante de ingreso. Por cada cirugía del día en curso se ve: código, ubicación (quirófano o «Sala N») y
etapa («En espera de ingreso», «Cirugía en curso» o «En recuperación»). Nunca se muestran nombre, apellido, DNI ni
procedimiento. Cuando el paciente pasa a postoperatorio, recibe el alta o se cancela la cirugía, la fila
desaparece. Se eligió el código en lugar del nombre para cumplir el principio de minimización de la Ley 25.326 y la
confidencialidad de la Ley 26.529: cualquier persona en la sala puede ver la pantalla. La misma vista está en la app
sin iniciar sesión, con un buscador por código.</p>

<h3>6.5 Autenticación del paciente</h3>
<p>El paciente se autentica con el <b>email registrado en su ficha + su DNI</b> (con o sin puntos), tanto en la app
móvil como en la web (opción «Soy paciente»). Se eligió así porque el buyer persona tiene un nivel tecnológico medio
y no queremos que tenga que recordar una contraseña. En el primer ingreso el sistema le crea automáticamente su
cuenta con rol paciente vinculada a su ficha. Medidas de seguridad: mensaje de error genérico (no revela si existe
el DNI), límite de 10 intentos cada 15 minutos, sesión JWT de 7 días guardada en almacenamiento seguro del celular, y
acceso únicamente a su propia información. El personal del hospital, en cambio, ingresa con email y contraseña
creados por el administrador.</p>

<h3>6.6 Alertas de complicaciones postoperatorias: quién las valida</h3>
<p>El sistema <b>genera</b> la alerta automáticamente y el <b>médico la valida</b>. Disparadores: el paciente reporta dolor
≥ 8/10, fiebre o sangrado, o un control postoperatorio queda «con complicaciones». La alerta nace «pendiente» y
aparece en la pantalla Alertas y en la historia clínica del paciente, con aviso en tiempo real. Sólo el rol médico
puede validarla: la <b>confirma</b> (requiere intervención: llamar al paciente, adelantar el control, indicar una
consulta) o la <b>descarta</b>, escribiendo siempre una observación. Queda registrado qué médico la validó y cuándo.
El resto del personal clínico la ve pero no puede validarla. El sistema no diagnostica: sólo avisa.</p>

<h2>7. Tecnologías y APIs</h2>
{table(["Tecnología","Implementación"],[
 ("Lenguaje","TypeScript (web, backend y app móvil)"),
 ("Aplicación web (frontend)","React + Vite + Tailwind CSS"),
 ("Aplicación móvil","React Native + Expo (Android)"),
 ("Servidor (backend)","Node.js + Express"),
 ("Base de datos y ORM","PostgreSQL + Prisma ORM"),
 ("Autenticación","JWT (personal: email + contraseña; paciente: email + DNI)"),
 ("Tiempo real","<b>Socket.IO</b> (panel interno y pantalla de sala). No se usa Pusher."),
 ("Notificaciones push","Firebase Cloud Messaging"),
 ("Emails","Brevo API"),
 ("Despliegue","Render: un web service (API REST, Socket.IO y aplicación web) + PostgreSQL administrado"),
 ("Control de versiones","Git + GitHub")], "ids")}
<h3>7.1 Diferencial del proyecto</h3>
{ul(["Seguimiento completo del paciente en las tres etapas.","Información en tiempo real para el equipo, el paciente y la familia.","Pantalla de sala que informa sin exponer datos personales.","Alertas de complicaciones que llegan al médico para su validación.","Enfoque en clínicas especializadas y menor carga operativa."])}

<h2>8. Alcance del proyecto</h2>
<h3>8.1 Funcionalidades del sistema</h3>
{table(["Funcionalidad","Descripción","Tipo","Aplica a"],[
 ("Gestión de pacientes","Alta, edición, búsqueda y baja lógica.","ABM","Web"),
 ("Gestión de cirugías y quirófanos","Programación, código de seguimiento y quirófanos.","ABM","Web"),
 ("Gestión de turnos","Agenda semanal y lista.","ABM","Web"),
 ("Estados en tiempo real","Flujo validado con checklist obligatorio.","Lógica de negocio","Ambas"),
 ("Checklist preoperatorio","Plantilla configurable; verificación del personal y marca del paciente.","Lógica de negocio","Ambas"),
 ("Pantalla de sala","Código de seguimiento, ubicación y etapa.","Reporte","Ambas"),
 ("Registro de síntomas","Síntomas, dolor 0–10 y observaciones.","ABM","Ambas"),
 ("Alertas de complicaciones","Generación automática y validación médica.","Lógica de negocio","Web"),
 ("Seguimiento postoperatorio","Controles del equipo e indicaciones.","Lógica de negocio","Ambas"),
 ("Historia clínica","Vista consolidada y cronológica.","Reporte","Web"),
 ("Notificaciones","Push y emails automáticos con recordatorios.","Lógica de negocio","Ambas"),
 ("Mensajes y consultas","Mensajes del médico; consultas del paciente a recepción.","Lógica de negocio","Ambas"),
 ("Usuarios, roles y permisos","Administración de accesos por rol.","ABM","Web")])}
<h3>8.2 MVP (acotado)</h3>
{table(["Dentro del MVP","Fuera del MVP (trabajo futuro)"],[
 ("Gestión de pacientes, cirugías, turnos y quirófanos","Recordatorios de medicación y control de adherencia"),
 ("Estados en tiempo real con checklist obligatorio","Exportación de la historia clínica en PDF"),
 ("Pantalla de sala con código de seguimiento","Reportes y métricas de gestión"),
 ("Portal del paciente (web y app) con registro de síntomas","Integración con obras sociales y sistemas hospitalarios (HCE)"),
 ("Alertas de complicaciones validadas por el médico","Cobro de suscripciones (Mercado Pago)"),
 ("Notificaciones push y emails; mensajes y consultas","Firma digital del consentimiento, multi-sede, código de verificación por email")])}

<h2>9. Marco legal</h2>
<p>MediQs trata datos de salud, que la <b>Ley 25.326</b> de Protección de Datos Personales considera sensibles, y
gestiona información de la historia clínica alcanzada por la <b>Ley 26.529</b> de Derechos del Paciente. Medidas
adoptadas: minimización (la pantalla pública sólo muestra el código), control de acceso por rol, contraseñas con
hash y sesiones con vencimiento, HTTPS, trazabilidad de quién y cuándo modifica cada dato, baja lógica para conservar
la historia, acceso del paciente a su propia información y verificación del consentimiento firmado en el checklist.
El detalle está en el archivo «MediQs - Marco legal».</p>

<h2>10. Requisitos, modelos y planificación</h2>
<p>Los siguientes entregables forman parte de esta propuesta. Están incluidos abajo y además se suben como archivos
independientes (PDF y PNG/SVG en la carpeta <i>diagramas</i>):</p>
{table(["Entregable","Archivo"],[
 ("Requisitos funcionales y no funcionales","MediQs - Requisitos funcionales y no funcionales.pdf"),
 ("Casos de uso","MediQs - Casos de uso.pdf · diagramas/casos_de_uso.png"),
 ("DER","MediQs - DER.pdf · diagramas/der.png"),
 ("Diagrama de clases","MediQs - Diagrama de clases.pdf · diagramas/clases.png"),
 ("Diagrama de componentes","MediQs - Diagrama de componentes.pdf · diagramas/componentes.png"),
 ("Diseño de arquitectura","MediQs - Diseño de arquitectura.pdf · diagramas/arquitectura.png · diagramas/capas.png"),
 ("Diagrama de Gantt","MediQs - Diagrama de Gantt.pdf · diagramas/gantt.png"),
 ("Análisis de viabilidad, FODA, mapa de empatía, marco legal","PDF homónimos")])}
<div class="pb"></div>
{fig("casos_de_uso.png","Figura 2. Diagrama de casos de uso.")}
<div class="pb"></div>
{fig("der.png","Figura 3. DER.")}
{fig("clases.png","Figura 4. Diagrama de clases.")}
<div class="pb"></div>
{fig("componentes.png","Figura 5. Diagrama de componentes.", width="85%")}
<div class="pb"></div>
{fig("arquitectura.png","Figura 6. Arquitectura y despliegue.")}
{fig("gantt.png","Figura 7. Diagrama de Gantt.")}
"""
write("MediQs - Propuesta de Proyecto PL04 v1.2", ficha("MediQs - Propuesta de Proyecto PL04 v1.2", body))
