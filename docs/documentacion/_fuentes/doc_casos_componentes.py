from comun import *

# ---------------------------------------------------------------- Casos de uso
cu_rows = [
 ("CU-01","Iniciar sesión","Personal del hospital (email + contraseña); Paciente (email de su ficha + DNI)"),
 ("CU-02","Gestionar pacientes","Administrador, Administrativo, Recepcionista, Jefe de quirófano"),
 ("CU-03","Programar cirugías","Administrador, Administrativo, Jefe de quirófano"),
 ("CU-04","Gestionar turnos y quirófanos","Administrador, Administrativo, Jefe de quirófano"),
 ("CU-05","Gestionar usuarios y roles","Administrador"),
 ("CU-06","Actualizar estado de cirugía","Jefe de quirófano, Enfermero (y Administrador)"),
 ("CU-07","Completar checklist preoperatorio","Jefe de quirófano, Médico, Enfermero, Administrativo (y Administrador)"),
 ("CU-08","Ver seguimiento en tiempo real","Todo el personal del hospital"),
 ("CU-09","Consultar historia clínica","Médico, Enfermero, Jefe de quirófano, Administrativo, Administrador (no Recepcionista)"),
 ("CU-10","Cargar control postoperatorio","Médico, Enfermero, Jefe de quirófano (y Administrador)"),
 ("CU-11","Validar alertas de complicaciones","Médico (exclusivamente)"),
 ("CU-12","Enviar mensajes al paciente","Médico (y Administrador)"),
 ("CU-13","Responder consultas del paciente","Recepcionista, Administrativo (y Administrador)"),
 ("CU-14","Ver pantalla de sala (código de seguimiento)","Familiar (sin cuenta)"),
 ("CU-15","Consultar mi seguimiento y recibir notificaciones","Paciente"),
 ("CU-16","Registrar síntomas postoperatorios","Paciente"),
 ("CU-17","Enviar consulta a recepción","Paciente"),
]
body = f"""
<h1>Casos de uso</h1>
<p>Actores del sistema: Administrador, Jefe de quirófano, Médico, Enfermero, Recepcionista y Administrativo
(agrupados como <i>Personal del hospital</i>), Paciente y Familiar. Los permisos se derivan de los roles
definidos en el sistema (matriz <code>PERMISSIONS</code> del backend). El Familiar no tiene cuenta: sólo
consulta la pantalla pública de la sala de espera con el código de seguimiento que se le entrega.</p>
<h2 class="pb">Diagrama de casos de uso</h2>
{fig("casos_de_uso.png","Figura 1. Diagrama de casos de uso de MediQs.")}
<p class="small muted">La flecha hueca indica generalización: cada rol del personal hereda los casos CU-01 y CU-08
del actor <i>Personal del hospital</i>. El detalle completo de actores por caso de uso está en el listado.</p>
<div class="pb"></div>
<h2>Listado de casos de uso</h2>
{table(["ID","Caso de uso","Actor(es)"], cu_rows, "ids")}

<h2>Especificación — CU-01 Iniciar sesión</h2>
{spec([
 ("ID","CU-01"),
 ("Actores","Personal del hospital, Paciente"),
 ("Precondiciones","Personal: cuenta creada por el Administrador y activa. Paciente: ficha cargada con email y DNI."),
 ("Flujo principal","1. Personal: abre <i>/auth</i> en la web. Paciente: abre la pestaña Ingresar de la app (la web no tiene acceso de paciente).<br>2. Personal: ingresa email y contraseña. Paciente: ingresa el email de su ficha y su DNI (con o sin puntos).<br>3. El sistema valida las credenciales (contraseña con bcrypt, o email + DNI contra la ficha).<br>4. Si el paciente no tenía cuenta, se le crea una con rol paciente vinculada a su ficha.<br>5. Se emite un JWT de 7 días y se redirige al inicio según el rol."),
 ("Flujos alternativos","3a. Credenciales incorrectas: mensaje genérico «Email o DNI incorrectos» / «Credenciales inválidas».<br>3b. Más de 10 intentos en 15 minutos: se bloquea temporalmente (429).<br>3c. Cuenta desactivada: se rechaza el ingreso.<br>3d. Un usuario paciente intenta entrar a la web: se rechaza y se le indica que use la app."),
 ("Postcondiciones","El usuario queda autenticado y sólo ve las secciones permitidas por su rol."),
])}

<h2>Especificación — CU-06 Actualizar estado de cirugía</h2>
{spec([
 ("ID","CU-06"),
 ("Actor","Jefe de quirófano, Enfermero"),
 ("Precondiciones","Existe una cirugía registrada, el usuario tiene permiso para cambiar estados y el checklist preoperatorio está completo."),
 ("Flujo principal","1. Abre el detalle de la cirugía.<br>2. Selecciona el siguiente estado del flujo (programada → en quirófano → esperando en sala → postoperatorio → alta).<br>3. El sistema valida el permiso, la transición y el checklist, y persiste el cambio.<br>4. Se registra en el historial (estado, usuario, fecha).<br>5. Se emite un evento en tiempo real (Socket.IO) y se actualizan todas las vistas conectadas, incluida la pantalla de sala."),
 ("Flujos alternativos","3a. Sin permiso: la operación se rechaza (403).<br>3b. Checklist incompleto o transición inválida: se rechaza (409) indicando el motivo.<br>3c. Pase a «esperando en sala» sin número de sala: se pide el dato."),
 ("Postcondiciones","La cirugía queda en el nuevo estado y el cambio queda registrado; el paciente recibe una notificación push."),
])}

<h2>Especificación — CU-11 Validar alertas de complicaciones</h2>
{spec([
 ("ID","CU-11"),
 ("Actor","Médico (único rol con el permiso <i>alertas:validar</i>)"),
 ("Precondiciones","El sistema generó una alerta pendiente porque el paciente reportó dolor ≥ 8/10, fiebre o sangrado, o porque un control postoperatorio quedó «con complicaciones»."),
 ("Flujo principal","1. El médico abre la pantalla Alertas (o la pestaña Alertas de la historia clínica).<br>2. Revisa el motivo, el paciente y la cirugía asociada.<br>3. Escribe una observación obligatoria con lo que decidió.<br>4. Confirma la alerta (requiere intervención: llamar al paciente, adelantar el control, etc.) o la descarta.<br>5. El sistema guarda la decisión con el médico, la fecha y la observación, y actualiza el panel en tiempo real."),
 ("Flujos alternativos","4a. Usuario sin rol médico: el sistema no ofrece la acción y la API la rechaza (403).<br>4b. La alerta ya fue validada por otro médico: se informa (409)."),
 ("Postcondiciones","La alerta queda confirmada o descartada, con trazabilidad completa. El sistema no diagnostica: la decisión clínica es siempre del médico."),
])}

<h2>Especificación — CU-14 Ver pantalla de sala</h2>
{spec([
 ("ID","CU-14"),
 ("Actor","Familiar (sin cuenta)"),
 ("Precondiciones","Al ingresar el paciente, el familiar recibe un comprobante con el código de seguimiento de la cirugía (ej. CAT-01)."),
 ("Flujo principal","1. El familiar mira el televisor de la sala de espera (<i>/board</i>) o abre la app sin iniciar sesión.<br>2. Busca su código de seguimiento.<br>3. Ve el quirófano o la sala y la etapa: En espera de ingreso, Cirugía en curso o En recuperación.<br>4. La pantalla se actualiza sola en tiempo real (y cada 30 segundos como respaldo)."),
 ("Flujos alternativos","3a. El paciente pasó a postoperatorio, recibió el alta o se canceló la cirugía: la fila deja de mostrarse."),
 ("Postcondiciones","El familiar conoce el avance sin consultar al personal. Por privacidad nunca se muestran nombre, apellido, DNI ni procedimiento (Ley 25.326)."),
])}
"""
write("MediQs - Casos de uso", ficha("MediQs - Casos de uso", body))

# ------------------------------------------------------- Diagrama de componentes
body = f"""
<h1>Diagrama de componentes</h1>
<p>Componentes principales de la aplicación web, de la app móvil y del servidor, y sus interfaces de comunicación.
La aplicación web expone páginas (Acceso, Inicio, Pacientes, Historia clínica, Cirugías, Agenda, Alertas,
Notificaciones, Usuarios y Sala de espera), un contenedor de navegación con rutas protegidas
por permiso y un cliente de la API que combina REST y WebSocket (Socket.IO). La app móvil del paciente consume la
misma API REST. El servidor agrupa las rutas por recurso, una capa de seguridad (autenticación, permisos por rol y
manejo de errores) y una capa de librerías (Prisma, JWT, tiempo real, alertas clínicas, notificaciones y
recordatorios), que se comunica con PostgreSQL y con los servicios externos Firebase Cloud Messaging (notificaciones
push) y Brevo (envío de emails). En Render, el mismo servidor publica también la aplicación web.</p>
<h2>Diagrama de componentes</h2>
{fig("componentes.png","Figura 1. Diagrama de componentes.", width="88%")}
<h2>Interfaces</h2>
{table(["Interfaz","Origen → destino","Uso"],[
 ("REST /api (JSON + JWT)","Web y app → Servidor","Operaciones de negocio, autenticación y datos del paciente para la app (/api/me)."),
 ("WebSocket (Socket.IO)","Servidor → Web","Eventos surgery:* y alert:* para refrescar panel, alertas y pantalla de sala. Sin datos personales."),
 ("REST pública /api/public/board","Pantalla de sala y app → Servidor","Cirugías del día con código de seguimiento, ubicación y etapa (sin login)."),
 ("Prisma / SQL","Servidor → PostgreSQL","Persistencia con migraciones versionadas."),
 ("HTTPS FCM","Servidor → Firebase","Notificaciones push al paciente (web y móvil)."),
 ("HTTPS Brevo","Servidor → Brevo","Emails transaccionales con auditoría en RegistroEmail (EmailLog)."),
])}
"""
write("MediQs - Diagrama de componentes", ficha("MediQs - Diagrama de componentes", body))
