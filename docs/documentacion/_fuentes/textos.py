"""Textos compartidos entre documentos."""

# Análisis de viabilidad: documento propio y sección de la Propuesta PL04.
VIAB = """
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
