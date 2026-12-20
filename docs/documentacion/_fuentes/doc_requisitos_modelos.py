from comun import *

# ======================================================= RF / RNF
W = [
 ("Autenticación y usuarios", [
  ("RF-W01","El sistema debe permitir al personal iniciar sesión con email y contraseña y emitir un token JWT con vigencia de 7 días.","Personal","A"),
  ("RF-W02","La web debe ser de uso exclusivo del personal: no debe ofrecer acceso de paciente y debe rechazar a un usuario con rol paciente indicándole que ingrese desde la app.","Sistema","A"),
  ("RF-W03","El sistema debe limitar los intentos de inicio de sesión a 10 cada 15 minutos por IP.","Sistema","A"),
  ("RF-W04","El sistema debe restaurar la sesión al recargar y cerrarla cuando el token vence o es inválido.","Todos","A"),
  ("RF-W05","El sistema debe redirigir al personal a su inicio y mostrar en el menú sólo las secciones permitidas.","Todos","M"),
  ("RF-W06","El administrador debe poder crear usuarios con nombre, email, contraseña (mín. 8 caracteres) y uno o más roles; editar roles, activar/desactivar cuentas y resetear contraseñas.","usuarios:gestionar","A"),
  ("RF-W07","El sistema debe impedir que un administrador se desactive a sí mismo o se quite su rol de administrador.","Sistema","A"),
 ]),
 ("Pacientes e historia clínica", [
  ("RF-W08","El sistema debe permitir registrar pacientes con nombre, apellido y DNI obligatorios (DNI único) y datos opcionales de contacto y clínicos.","pacientes:escribir","A"),
  ("RF-W09","El sistema debe permitir buscar, editar y dar de baja lógica a los pacientes, conservando su historia.","pacientes:escribir","A"),
  ("RF-W10","El sistema debe mostrar la historia clínica consolidada: datos, cirugías con línea de tiempo, checklist, controles, síntomas, medicación vigente, alertas y emails.","clinica:ver","A"),
  ("RF-W11","El médico debe poder enviar mensajes al paciente (hasta 2000 caracteres), que le llegan por email y push.","mensajes:escribir","M"),
 ]),
 ("Cirugías, estados y checklist", [
  ("RF-W12","El sistema debe permitir programar cirugías con paciente, procedimiento, fecha y hora, quirófano, cirujano, prioridad y notas.","cirugias:escribir","A"),
  ("RF-W13","El sistema debe generar un código de seguimiento único por cirugía: 3 letras del procedimiento + correlativo por tipo (ej. CAT-01).","Sistema","A"),
  ("RF-W14","El sistema debe validar el flujo programada → en_quirofano → esperando_en_sala → postoperatorio → alta; cancelada sólo desde programada.","cirugias:cambiar_estado","A"),
  ("RF-W15","El sistema debe impedir avanzar de estado si el checklist preoperatorio está incompleto, y exigir el número de sala al pasar a «esperando en sala».","Sistema","A"),
  ("RF-W16","El sistema debe registrar cada cambio de estado (estado, usuario, fecha) y las horas de inicio y fin de la cirugía.","Sistema","A"),
  ("RF-W17","El sistema debe permitir configurar la plantilla del checklist y marcar sus ítems registrando quién y cuándo.","checklist:configurar / clinica:escribir","M"),
  ("RF-W18","El personal clínico debe poder cargar controles postoperatorios: estado, evolución, medicación, cumplimiento y observaciones.","postop:escribir","A"),
  ("RF-W19","El sistema debe mostrar un tablero del día (cirugías, quirófanos ocupados, demoras) actualizado en tiempo real.","panel:ver","M"),
 ]),
 ("Alertas de complicaciones postoperatorias", [
  ("RF-W20","El sistema debe generar una alerta pendiente cuando el paciente reporta dolor ≥ 8/10, fiebre o sangrado, o cuando un control queda «con complicaciones».","Sistema","A"),
  ("RF-W21","El sistema debe mostrar las alertas al personal clínico (pantalla Alertas e historia clínica) y avisar en tiempo real.","clinica:ver","A"),
  ("RF-W22","Sólo el médico debe poder validar una alerta: confirmarla o descartarla con una observación obligatoria, registrando quién y cuándo.","alertas:validar","A"),
 ]),
 ("Turnos, notificaciones y consultas", [
  ("RF-W23","El sistema debe permitir crear turnos (consulta, prequirúrgica, control, estudio), cambiar su estado y verlos en agenda semanal y lista.","turnos:escribir","A"),
  ("RF-W24","El sistema debe enviar emails automáticos (cirugía creada o reprogramada, alta, turno, mensaje del médico) y recordatorios 48 h y 24 h antes, sin duplicarlos.","Sistema","A"),
  ("RF-W25","El sistema debe enviar push al paciente en cada cambio de estado y registrar cada email como enviado, fallido u omitido.","Sistema / emails:ver","M"),
  ("RF-W26","Recepción debe poder responder las consultas que el paciente envía desde la app, dentro del plazo según urgencia (24 h urgente, 48 h normal).","consultas:responder","M"),
 ]),
 ("Datos del paciente para la app y pantalla de sala", [
  ("RF-W27","El servidor debe entregar al paciente autenticado desde la app sus datos, sus cirugías con su estado, su checklist (lectura), sus controles y los mensajes de su médico.","portal:paciente","A"),
  ("RF-W28","El servidor debe permitir que el paciente registre desde la app síntomas (al menos uno), nivel de dolor 0–10 y observaciones.","portal:paciente","A"),
  ("RF-W29","El sistema debe garantizar que el paciente sólo acceda a su propia información.","Sistema","A"),
  ("RF-W30","El sistema debe ofrecer una pantalla pública sin login con las cirugías del día en curso mostrando únicamente el código de seguimiento, la ubicación y la etapa.","Público","A"),
  ("RF-W31","La pantalla de sala debe actualizarse en tiempo real y, como respaldo, cada 30 segundos.","Público","M"),
 ]),
]
M = [
 ("RF-M01","La app debe mostrar sin iniciar sesión el tablero público del día (código de seguimiento, quirófano y etapa) y permitir filtrarlo por código.","Familiar","A"),
 ("RF-M02","La app debe actualizar el tablero cada 30 segundos y al deslizar hacia abajo.","Familiar","M"),
 ("RF-M03","La app debe permitir al paciente iniciar sesión con el email registrado en su ficha y su DNI.","Paciente","A"),
 ("RF-M04","La app debe guardar la sesión en almacenamiento seguro del dispositivo y renovarla al abrirse.","Sistema","A"),
 ("RF-M05","La app debe mostrar las cirugías del paciente con su estado (incluido el número de sala) y su checklist, permitiendo marcar «Lo hice».","Paciente","A"),
 ("RF-M06","La app debe permitir registrar síntomas (al menos uno), dolor 0–10 y observaciones, y ver el historial.","Paciente","A"),
 ("RF-M07","La app debe mostrar los controles postoperatorios y la guía de cuidados.","Paciente","A"),
 ("RF-M08","La app debe mostrar los mensajes del médico y permitir enviar consultas a recepción con urgencia normal o urgente.","Paciente","M"),
 ("RF-M09","La app debe registrar el token FCM y recibir push por cambio de estado, recordatorios, alta y mensajes.","Paciente","M"),
 ("RF-M10","Al cerrar sesión, la app debe borrar la sesión y dar de baja el token push del dispositivo.","Paciente","A"),
]
RNF = [
 ("RNF-01","Seguridad","Contraseñas con bcrypt, JWT firmado con vencimiento, cabeceras seguras (helmet), CORS restringido, límite de intentos de login y autorización centralizada por rol validada en el backend."),
 ("RNF-02","Privacidad (Ley 25.326)","Minimización: la pantalla pública y los eventos en tiempo real nunca incluyen nombre, DNI ni procedimiento; sólo código de seguimiento, ubicación y etapa."),
 ("RNF-03","Confidencialidad e integridad (Ley 26.529)","Trazabilidad de quién y cuándo modifica estados, checklist, controles y alertas; baja lógica de pacientes; el paciente accede a su propia información."),
 ("RNF-04","Integridad de datos","El cambio de estado y su historial se guardan en una transacción; el código de seguimiento se genera con un contador atómico."),
 ("RNF-05","Disponibilidad y tolerancia a fallos","Un fallo de email o push nunca interrumpe la operación; queda auditado. La pantalla de sala tiene refresco de respaldo cada 30 s."),
 ("RNF-06","Usabilidad","Interfaz en español, responsive (celular, tablet y escritorio), tipografía grande en la pantalla de sala y estados de carga, error y vacío."),
 ("RNF-07","Rendimiento","Actualizaciones por WebSocket en lugar de recargas; carga diferida por página; el tablero responde en menos de 2 s con el volumen del MVP."),
 ("RNF-08","Mantenibilidad","TypeScript en los tres proyectos, validación de entradas con Zod, configuración centralizada y migraciones versionadas."),
 ("RNF-09","Portabilidad y despliegue","Servidor, web y app como módulos independientes; configuración por variables de entorno; despliegue en Render con un único web service (API, Socket.IO y aplicación web en el mismo origen) y PostgreSQL administrado, con HTTPS."),
]
body = "<h1>Requisitos funcionales y no funcionales</h1>"
body += "<p>Requisitos de la versión actual de MediQs (MVP). Prioridad: A = esencial, M = importante. El permiso indicado es el que valida el backend.</p>"
body += "<h2>Requisitos funcionales — Web</h2>"
for title, rows in W:
    body += f"<h3>{title}</h3>" + table(["ID","Requisito","Actor / permiso","Prior."], rows, "ids")
body += "<h2>Requisitos funcionales — App móvil (paciente y familiares)</h2>" + table(["ID","Requisito","Actor","Prior."], M, "ids")
body += "<h2>Requisitos no funcionales</h2>" + table(["ID","Categoría","Requisito"], RNF, "ids")
write("MediQs - Requisitos funcionales y no funcionales", ficha("MediQs - Requisitos funcionales y no funcionales", body))

# ======================================================= DER
from traducir_diagramas import ENT, ENUM, CAMPO
desc = [
 ("User","Cuenta de acceso (personal o paciente). Email único, contraseña con hash, estado activo."),
 ("UserRole","Roles de cada usuario (un usuario puede tener varios). Enumeración Rol."),
 ("Patient","Ficha del paciente. DNI único, baja lógica (eliminado_en) y vínculo opcional a su cuenta (id_usuario)."),
 ("OperatingRoom","Quirófanos (código, nombre, piso, activo)."),
 ("Surgery","Cirugía con código de seguimiento público, estado, horarios, quirófano y sala de espera."),
 ("SurgeryStatusHistory","Historial de cambios de estado: quién, cuándo y nota."),
 ("SurgeryCodeCounter","Último número usado por prefijo para generar códigos correlativos (CAT-01, CAT-02…)."),
 ("Appointment","Turnos (consulta, prequirúrgica, control, estudio) y su estado."),
 ("ChecklistTemplate","Plantilla configurable del checklist preoperatorio."),
 ("SurgeryChecklistItem","Ítem del checklist de una cirugía: verificación del personal y marca propia del paciente."),
 ("SymptomReport","Reporte de síntomas del paciente (lista de síntomas, dolor 0–10, observaciones)."),
 ("PostopRecord","Control postoperatorio del equipo (estado, evolución, medicación, cumplimiento)."),
 ("ClinicalAlert","Alerta de posible complicación generada por un síntoma o un control; estado pendiente / confirmada / descartada y médico que la validó."),
 ("PatientMessage","Mensaje del médico al paciente y resultado del envío por email."),
 ("PatientInquiry","Consulta del paciente a recepción, urgencia, vencimiento y respuesta."),
 ("FcmToken","Tokens de dispositivos para notificaciones push."),
 ("EmailLog","Auditoría de emails enviados, fallidos u omitidos."),
]
dic = [(ENT[m], d, f"<code>{m}</code>") for m, d in desc]
enums = [(v, f"<code>{k}</code>") for k, v in ENUM.items()]
pares = sorted(((v, k) for k, v in CAMPO.items() if k != "pass"), key=lambda x: x[0])
mitad = (len(pares) + 1) // 2
izq, der_ = pares[:mitad], pares[mitad:] + [("", "")] * (mitad - len(pares[mitad:]))
attrs = [(a, f"<code>{b}</code>" if b else "", c, f"<code>{d}</code>" if d else "") for (a, b), (c, d) in zip(izq, der_)]
body = f"""<h1>DER — Diagrama entidad-relación</h1>
<p>Modelo de datos de MediQs sobre PostgreSQL, construido a partir del esquema de Prisma
(<code>backend/prisma/schema.prisma</code>), que es la fuente de verdad. Las entidades, atributos y tipos se
muestran en español; las tablas de correspondencia de abajo indican el nombre exacto que tiene cada uno en el
código. PK: clave primaria; FK: clave foránea; UQ: valor único. La pata de gallo indica el lado «muchos»; el
círculo indica que la relación es opcional. Tipos: Texto, Entero, Booleano y FechaHora; el signo «?» marca un
atributo opcional.</p>
<h2 class="pb">Diagrama entidad-relación</h2>
{fig("der.png","Figura 1. Diagrama entidad-relación de MediQs.")}
<h2>Diccionario de entidades</h2>
{table(["Entidad","Descripción","Modelo en el código"], dic, "ids")}
<h2>Enumeraciones</h2>
{table(["Enumeración","Nombre en el código"], enums, "ids")}
<h2>Correspondencia de atributos</h2>
<p class="small muted">Los atributos <i>id</i>, <i>email</i>, <i>token</i> y <i>error</i> se llaman igual en el código.</p>
{table(["Atributo","En el código","Atributo","En el código"], attrs, "ids")}"""
write("MediQs - DER", ficha("MediQs - DER", body, landscape=True))

# ======================================================= Clases
body = f"""<h1>Diagrama de clases</h1>
<p>Clases del dominio de MediQs con sus atributos y operaciones principales, y el servicio de notificaciones
que usan (Socket.IO para tiempo real, Firebase Cloud Messaging para push y Brevo para emails). En rojo se
destaca <b>AlertaClínica</b>: la generan un reporte de síntomas o un control postoperatorio y la valida
exclusivamente un usuario con rol médico.</p>
<h2 class="pb">Diagrama de clases</h2>
{fig("clases.png","Figura 1. Diagrama de clases del dominio.")}
<p class="small muted">Los nombres se muestran en español; su equivalente en el código figura en el documento DER (por ejemplo, Cirugía = <code>Surgery</code>, AlertaClínica = <code>ClinicalAlert</code>).</p>
<h2>Reglas de negocio representadas</h2>
{ul([
 "<b>Cirugía.cambiarEstado</b>: sólo transiciones válidas; requiere checklist completo; «esperando en sala» exige número de sala.",
 "<b>Paciente.iniciarSesionPaciente</b>: email de la ficha + DNI; crea la cuenta con rol paciente en el primer ingreso.",
 "<b>AlertaClínica.validar</b>: sólo rol médico, con observación obligatoria; registra médico y fecha.",
 "<b>ItemChecklist</b>: se copia de la plantilla activa (snapshot); el personal verifica y el paciente puede marcar «Lo hice».",
])}"""
write("MediQs - Diagrama de clases", ficha("MediQs - Diagrama de clases", body, landscape=True))
