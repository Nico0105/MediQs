from comun import *

# ===================================================== Manual de usuario
body = f"""<h1>Manual de usuario</h1>
<p>Cómo usar MediQs según tu rol: el personal del hospital trabaja en el panel web, el paciente sigue su cirugía
desde la app móvil, y los familiares miran la pantalla de la sala de espera.</p>
<h2>1. Acceso al sistema</h2>
{ol(["Abrí el sistema en el navegador: versión publicada en Render (https://mediqs-s71i.onrender.com) o, en desarrollo, http://localhost:3000.",
 "<b>Personal del hospital:</b> ingresá tu email y contraseña. No hay registro público: las cuentas las crea el administrador.",
 "<b>Paciente:</b> no usa la web. Ingresa desde la app móvil con el email que dejó en la clínica y su DNI (ver punto 6).",
 "El sistema te lleva a Inicio con las secciones de tu rol. Para salir, abrí el menú de tu avatar y elegí cerrar sesión."])}
<div class="note">Se permiten hasta 10 intentos de inicio de sesión cada 15 minutos. La sesión dura 7 días.</div>
<h3>Usuarios de prueba (sólo demo)</h3>
{table(["Rol","Email","Contraseña / DNI"],[
 ("Administrador","admin@mediqs.local","Admin123!"),("Jefe/a de quirófano","jefe@mediqs.local","Jefe123!"),
 ("Médico/a","medico@mediqs.local","Medico123!"),("Enfermero/a","enfermero@mediqs.local","Enfermero123!"),
 ("Recepcionista","recepcion@mediqs.local","Recepcion123!"),("Administrativo/a","administrativo@mediqs.local","Administrativo123!"),
 ("Paciente (Juan Pérez)","paciente@mediqs.local","DNI 30111222 (o contraseña Paciente123!)")])}
<h2>2. Qué puede hacer cada rol</h2>
{table(["Acción","Admin","Jefe","Médico","Enferm.","Recep.","Adm.","Paciente"],[
 ("Ver panel (Inicio, Cirugías, Pacientes, Agenda)","✓","✓","✓","✓","✓","✓","—"),
 ("Alta y edición de pacientes","✓","✓","—","—","✓","✓","—"),
 ("Programar turnos, cirugías y quirófanos","✓","✓","—","—","—","✓","—"),
 ("Cambiar el estado de una cirugía","✓","✓","—","✓","—","—","—"),
 ("Ver historia clínica y alertas, marcar checklist","✓","✓","✓","✓","—","✓","—"),
 ("Cargar controles postoperatorios","✓","✓","✓","✓","—","—","—"),
 ("<b>Validar alertas de complicaciones</b>","—","—","✓","—","—","—","—"),
 ("Enviar mensajes al paciente","✓","—","✓","—","—","—","—"),
 ("Responder consultas del paciente","✓","—","—","—","✓","✓","—"),
 ("Gestionar usuarios y roles","✓","—","—","—","—","—","—"),
 ("Seguimiento propio (sólo en la app)","—","—","—","—","—","—","✓")])}
<h2>3. Inicio, pacientes y cirugías</h2>
<p><b>Inicio:</b> cirugías de hoy, quirófanos ocupados y demoras, con el estado de cada quirófano. Se actualiza en tiempo real.</p>
<p><b>Pacientes:</b> «Nuevo paciente» con nombre, apellido y DNI (obligatorios) y datos de contacto. Cargá el email: es el que el paciente usa para ingresar y a donde le llegan los avisos. La baja es lógica: la historia se conserva.</p>
<p><b>Cirugías:</b> «Programar cirugía» con paciente, procedimiento, fecha, quirófano, cirujano y prioridad. El sistema genera el <b>código de seguimiento</b> (ej. CAT-01) que se imprime y se entrega al familiar. Para avanzar de etapa el checklist debe estar completo; al pasar a «Esperando en sala» hay que indicar el número de sala.</p>
{fig("estados.png","Figura 1. Etapas válidas de una cirugía.", width="85%")}
<h2>4. Alertas clínicas</h2>
<p>Cuando el paciente reporta dolor de 8 o más, fiebre o sangrado, o un control queda «con complicaciones», aparece una alerta en <b>Alertas</b> y en la pestaña Alertas de la historia clínica.</p>
{ol(["Si sos médico, abrí la alerta pendiente y revisá el paciente y la cirugía.","Escribí una observación (obligatoria) con lo que decidiste.","Tocá <b>Confirmar (requiere intervención)</b> o <b>Descartar</b>. Queda registrado tu nombre y la hora.","El resto del personal clínico ve la alerta y su resultado, pero no puede validarla."])}
<h2>5. Agenda, notificaciones, consultas y usuarios</h2>
<p><b>Agenda:</b> turnos por semana o en lista (consulta, prequirúrgica, control, estudio) y su estado.
<b>Notificaciones:</b> auditoría de emails enviados, fallidos u omitidos. <b>Consultas:</b> recepción responde lo que el paciente envía desde la app (urgente 24 h, normal 48 h). <b>Usuarios:</b> el administrador crea cuentas, asigna roles, desactiva o resetea contraseñas.</p>
<h2>6. App del paciente</h2>
{ul(["<b>Ingreso:</b> en la pestaña Ingresar, el email que dejaste en la clínica y tu DNI (con o sin puntos). La primera vez se crea tu cuenta automáticamente.",
 "<b>Tu cirugía:</b> etapa actual, número de sala y checklist preoperatorio (podés marcar «Lo hice» en la app).",
 "<b>¿Cómo te sentís hoy?:</b> marcá síntomas, nivel de dolor 0–10 y observaciones. Si reportás dolor fuerte, fiebre o sangrado, tu médico recibe una alerta.",
 "<b>Indicaciones y mensajes:</b> controles de tu equipo y mensajes de tu médico; podés enviar consultas a recepción.",
 "Recibís notificaciones push y emails con recordatorios 48 h y 24 h antes y en cada cambio de etapa."])}
<h2>7. Pantalla de la sala de espera</h2>
<p>Pensada para un televisor (<i>/board</i>, sin iniciar sesión) y disponible en la app sin sesión. Muestra las cirugías del día en curso con el <b>código de seguimiento</b>, el lugar (quirófano o «Sala N») y la etapa: En espera de ingreso, Cirugía en curso o En recuperación. <b>No muestra nombre, apellido, DNI ni procedimiento.</b> El familiar busca el código impreso en su comprobante. Se actualiza al instante y cada 30 segundos.</p>
<h2>8. Problemas frecuentes</h2>
{table(["Mensaje o situación","Qué hacer"],[
 ("«No se puede avanzar: falta completar el checklist…»","Marcá los ítems pendientes que indica el mensaje."),
 ("«Transición inválida…»","Seguí el orden: quirófano → sala → postoperatorio → alta."),
 ("«Email o DNI incorrectos» (paciente)","Verificá que el email sea el cargado en la ficha; si no, pedí a recepción que lo corrija."),
 ("«Demasiados intentos…»","Esperá 15 minutos."),
 ("No puedo validar una alerta","Sólo el rol médico puede validarlas."),
 ("No veo una sección del menú","Tu rol no tiene ese permiso; pedíselo al administrador.")])}
"""
write("MediQs - Manual de usuario", ficha("MediQs - Manual de usuario", body))

# ===================================================== Casos de prueba
cp = [
 ("CP-01","Ingresar con admin@mediqs.local / Admin123!.","Ingresa y ve Inicio con el menú completo.","W01"),
 ("CP-02","Ingresar con contraseña incorrecta.","«Credenciales inválidas»; no ingresa.","W01"),
 ("CP-03","Web: abrir /auth.","Sólo pide email y contraseña del personal; no hay acceso de paciente.","W02"),
 ("CP-04","App: ingresar con paciente@mediqs.local y un DNI equivocado.","«Email o DNI incorrectos» (401).","M03"),
 ("CP-05","App: paciente nuevo (sin cuenta) ingresa con email + DNI.","Se crea la cuenta con rol paciente vinculada a la ficha.","M03"),
 ("CP-06","11 intentos de login fallidos seguidos.","Desde el 11.º: «Demasiados intentos…» (429).","W03"),
 ("CP-07","Admin intenta desactivar su propia cuenta.","Se rechaza (400).","W07"),
 ("CP-08","Recepcionista abre la historia clínica.","Sin acceso (403).","W10"),
 ("CP-09","Crear paciente con DNI existente.","Conflicto (409); no se duplica.","W08"),
 ("CP-10","Programar dos cirugías «Cataratas».","Códigos CAT-NN correlativos distintos.","W13"),
 ("CP-11","Pasar a «en quirófano» con checklist incompleto.","409 con los ítems pendientes.","W15"),
 ("CP-12","Desde «programada» pasar directo a «alta».","409 Transición inválida.","W14"),
 ("CP-13","Pasar a «esperando en sala» sin número de sala.","Se pide el número de sala.","W15"),
 ("CP-14","Médico intenta cambiar el estado de una cirugía.","403 Prohibido.","W14"),
 ("CP-15","Paciente reporta fiebre con dolor 9.","Se crean 2 alertas pendientes (fiebre y dolor intenso) visibles en Alertas.","W20 W21"),
 ("CP-16","Enfermero carga un control «con complicaciones».","Se crea una alerta pendiente de tipo complicación.","W20"),
 ("CP-17","Jefe de quirófano intenta validar una alerta (PATCH /api/alerts/:id/review).","403 Permiso denegado; la UI muestra «Sólo un médico puede validar».","W22"),
 ("CP-18","Médico confirma una alerta sin observación.","El botón queda deshabilitado; la API responde 400.","W22"),
 ("CP-19","Médico confirma una alerta con observación.","Queda «Confirmada» con su nombre, fecha y observación.","W22"),
 ("CP-20","Validar una alerta ya validada.","409 «La alerta ya fue validada».","W22"),
 ("CP-21","Paciente consulta su historia (GET /api/me/history).","No recibe alertas clínicas (uso interno).","W29"),
 ("CP-22","Abrir /board sin sesión con una cirugía en curso.","Muestra código, lugar y etapa; nunca nombre, DNI ni procedimiento.","W30"),
 ("CP-23","Revisar la respuesta de GET /api/public/board.","No contiene ningún campo con datos del paciente.","W30 RNF-02"),
 ("CP-24","Cambiar un estado con /board abierto en otra ventana.","Se actualiza sin recargar.","W31"),
 ("CP-25","Crear turno «prequirúrgica».","Aparece en la agenda y se registra el email.","W23"),
 ("CP-26","Programar cirugía para paciente sin email.","Se crea igual; el email queda «omitido».","W25 RNF-05"),
 ("CP-27","App sin sesión: filtrar el tablero por «FAC-01».","Sólo aparece esa cirugía.","M01"),
 ("CP-28","App: ingresar con email + DNI y reabrir la app.","Sigue con la sesión iniciada.","M03 M04"),
 ("CP-29","App: registrar síntomas dolor 5 + inflamación.","Se guarda y se ve en la historia clínica web; no genera alerta.","M06"),
 ("CP-30","App: cerrar sesión desde Perfil.","Vuelve a Tablero/Ingresar; se borra el token push.","M10"),
]
body = f"""<h1>Casos de prueba</h1>
<p>Casos funcionales para ejecutar sobre los datos del seed (usuarios demo y paciente Juan Pérez, cirugía FAC-01).
Cada caso indica el requisito que cubre (documento «Requisitos funcionales y no funcionales»). La columna
«Resultado» se completa al ejecutarlos.</p>
<h2>Casos de prueba funcionales</h2>
{table(["ID","Caso / pasos","Resultado esperado","Req.","Resultado"], [r+("",) for r in cp], "ids")}"""
write("MediQs - Casos de prueba", ficha("MediQs - Casos de prueba", body))
