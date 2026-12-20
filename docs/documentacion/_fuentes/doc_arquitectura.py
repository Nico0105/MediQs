from comun import *

body = f"""<h1>Diseño de arquitectura</h1>
<p>Este documento describe cómo está construido MediQs: qué piezas lo forman, cómo se comunican, dónde se
ejecutan y por qué se eligió cada tecnología. Complementa al diagrama de componentes (estructura interna de cada
aplicación) con la vista de despliegue, la vista en capas y los flujos principales.</p>

<h2>1. Estilo arquitectónico</h2>
<p>MediQs sigue una arquitectura <b>cliente-servidor en capas</b>. Hay tres clientes —la aplicación web del
personal y del paciente, la app móvil y la pantalla de la sala de espera— que consumen un único servidor. El
servidor es un <b>monolito modular</b>: un solo proceso Node.js organizado en rutas por recurso, una capa de
seguridad y librerías de negocio, que accede a una base PostgreSQL. Para una institución mediana y un equipo de
desarrollo de una persona, un único servidor es más simple de desplegar, probar y mantener que varios
microservicios, sin perder la separación de responsabilidades.</p>
{ul([
 "<b>Mismo origen:</b> en producción el servidor publica la API REST, el canal de tiempo real y la aplicación web compilada desde la misma dirección. No hace falta configurar CORS para la web y el WebSocket usa el mismo certificado HTTPS.",
 "<b>API sin estado:</b> cada pedido lleva su token JWT, así que el servidor no guarda sesiones en memoria.",
 "<b>Tiempo real por eventos:</b> cuando cambia una cirugía o aparece una alerta, el servidor emite un evento por Socket.IO y los clientes actualizan sus datos sin recargar.",
])}

<h2>2. Vista de despliegue</h2>
<p>El sistema corre en <b>Render</b>, dentro del proyecto MediQs (entorno Production), con dos recursos: un
<i>web service</i> que ejecuta el servidor Node.js y una base PostgreSQL administrada. Cada vez que se sube un
cambio a la rama del repositorio en GitHub, Render compila la aplicación web y el servidor, aplica las
migraciones de la base y vuelve a publicar el sistema.</p>
{fig("arquitectura.png","Figura 1. Arquitectura y despliegue de MediQs.")}
{table(["Nodo","Tecnología","Responsabilidad"],[
 ("Navegador (personal y paciente)","React 18 + Vite + Tailwind CSS","Panel de gestión por rol y portal «Mi seguimiento» del paciente."),
 ("Televisor de la sala de espera","Navegador en pantalla completa (/board)","Muestra código de seguimiento, ubicación y etapa. Sin inicio de sesión ni datos personales."),
 ("Celular","App React Native + Expo","Tablero público para familiares y portal del paciente con notificaciones push."),
 ("Web service «mediqs»","Node.js 22 + Express + TypeScript + Socket.IO","API REST, tiempo real, tareas programadas y publicación de la web."),
 ("Base «mediqs-db»","PostgreSQL administrado (Prisma ORM)","Persistencia de todos los datos, con migraciones versionadas."),
 ("Firebase Cloud Messaging","Servicio de Google","Entrega de notificaciones push a la web y a la app."),
 ("Brevo","API de emails transaccionales","Avisos de cambio de estado, alta, recordatorios y mensajes del médico."),
])}

<h2>3. Vista en capas</h2>
{fig("capas.png","Figura 2. Capas del sistema.", width="92%")}
{table(["Capa","Qué hace","Dónde está en el código"],[
 ("Presentación","Pantallas, navegación protegida por permiso, formularios y consumo de la API.","frontend/src (pages, components, lib) · mediqs-mobile/src (screens)"),
 ("API","Recibe los pedidos HTTP, valida los datos de entrada y arma las respuestas.","backend/src/routes"),
 ("Seguridad","Cabeceras seguras, CORS, límite de intentos de login, verificación del JWT y permisos por rol.","backend/src/server.ts · backend/src/middleware"),
 ("Lógica de negocio","Reglas del flujo de estados, códigos de seguimiento, alertas clínicas, notificaciones y recordatorios.","backend/src/lib"),
 ("Datos","Modelo de datos, consultas y migraciones.","backend/prisma (schema.prisma, migrations)"),
])}

<h2>4. Decisiones de diseño</h2>
{table(["Decisión","Alternativa considerada","Motivo"],[
 ("Un único servidor Express (monolito modular)","Microservicios","Menor complejidad de despliegue y de pruebas para el alcance del MVP; los módulos ya están separados por recurso."),
 ("PostgreSQL + Prisma","MongoDB","Los datos son relacionales (paciente → cirugías → checklist, controles, alertas); Prisma da tipos y migraciones versionadas."),
 ("Socket.IO para tiempo real","Servicio externo de tiempo real (de pago)","Corre dentro del mismo servidor, sin costo ni dependencia de un servicio externo, y reconecta solo."),
 ("JWT con vencimiento de 7 días","Sesiones en servidor","API sin estado, igual para la web y para la app móvil."),
 ("Web y API en el mismo origen","Sitio estático separado","Un solo servicio en Render, sin CORS para la web y con WebSocket por el mismo HTTPS."),
 ("React Native + Expo","App nativa por plataforma","Un único código para Android e iOS, con la misma lógica de API que la web."),
 ("Firebase Cloud Messaging y Brevo","Servidor de correo propio","Servicios con plan gratuito, confiables y con auditoría de envíos (registro de emails)."),
])}

<h2>5. Flujos principales</h2>
<h3>5.1 Cambio de estado en tiempo real</h3>
{ol([
 "El jefe de quirófano o el enfermero pide el cambio desde la web (<code>PATCH /api/surgeries/:id/status</code>).",
 "La capa de seguridad verifica el token y el permiso <i>cirugias:cambiar_estado</i>; la lógica de negocio valida que la transición sea posible y que el checklist esté completo.",
 "Se guarda el nuevo estado y una fila en el historial de estados (quién y cuándo).",
 "El servidor emite el evento <code>surgery:update</code> por Socket.IO, sin datos personales.",
 "El panel interno y la pantalla de la sala de espera vuelven a pedir sus datos; la pantalla sólo recibe código de seguimiento, ubicación y etapa.",
 "Si corresponde, se envía email (Brevo) y notificación push (FCM) al paciente.",
])}
<h3>5.2 Alerta clínica validada por el médico</h3>
{ol([
 "El paciente reporta síntomas desde la app o la web; si informa dolor ≥ 8/10, fiebre o sangrado, el servidor crea una alerta <i>pendiente</i>. Lo mismo ocurre si un control postoperatorio queda «con complicaciones».",
 "Se emite <code>alert:new</code> y la alerta aparece en la pantalla Alertas y en la historia clínica.",
 "Sólo un usuario con rol médico (permiso <i>alertas:validar</i>) puede confirmarla o descartarla, con una observación obligatoria (<code>PATCH /api/alerts/:id/review</code>).",
 "Se registran médico, fecha y nota, y se emite <code>alert:reviewed</code>. Si otro médico ya la había validado, el servidor responde 409.",
])}
<h3>5.3 Ingreso del paciente</h3>
{ol([
 "El paciente elige «Soy paciente» en la web o abre la app e ingresa su email y su DNI (<code>POST /api/auth/patient-login</code>).",
 "El servidor busca la ficha con ese email y DNI; en el primer ingreso crea la cuenta con rol paciente y la vincula a la ficha.",
 "Devuelve un JWT; la web lo guarda en el navegador y la app en el almacenamiento seguro del dispositivo (SecureStore).",
 "El paciente sólo puede consultar su propia información (rutas <code>/api/me</code>).",
])}

<h2>6. Seguridad y privacidad</h2>
{table(["Aspecto","Medida"],[
 ("Transporte","HTTPS en todo el sistema (certificado de Render); WebSocket seguro (WSS)."),
 ("Autenticación","Contraseñas con hash bcrypt; JWT firmado con un secreto generado por Render; vencimiento de 7 días; máximo 10 intentos de login por IP cada 15 minutos."),
 ("Autorización","Matriz de permisos por rol validada en el servidor en cada ruta; la web oculta las opciones que el rol no puede usar."),
 ("Cabeceras","Helmet con política de seguridad de contenido (CSP) que sólo permite el propio origen, Google Fonts y Firebase."),
 ("Validación","Los datos de entrada se validan con Zod antes de llegar a la base."),
 ("Privacidad","La pantalla pública y los eventos de tiempo real nunca llevan nombre, DNI ni procedimiento (Ley 25.326). La historia clínica conserva trazabilidad y baja lógica (Ley 26.529)."),
])}

<h2>7. Atributos de calidad</h2>
{table(["Atributo","Cómo se cubre"],[
 ("Rendimiento","Actualización por eventos en lugar de recargas; consultas con índices por estado y fecha; la web se sirve compilada y optimizada por Vite."),
 ("Disponibilidad","Render reinicia el servicio si falla y controla su salud con <code>/health</code>. En el plan gratuito el servicio se suspende sin uso y tarda unos segundos en volver."),
 ("Escalabilidad","El servidor no guarda sesiones, por lo que puede pasar a un plan con más instancias; la base puede crecer de plan sin cambiar el código."),
 ("Mantenibilidad","TypeScript en todo el sistema, módulos separados por recurso, esquema único en Prisma y migraciones versionadas."),
 ("Portabilidad","Configuración por variables de entorno; el mismo código corre en local (PostgreSQL instalado o en Docker) y en Render."),
])}

<h2>8. Organización del repositorio</h2>
{table(["Carpeta","Contenido"],[
 ("backend/","Servidor: server.ts, rutas, middleware, librerías, esquema y migraciones de Prisma, datos de prueba."),
 ("frontend/","Aplicación web: páginas, componentes, cliente de la API, permisos y navegación."),
 ("mediqs-mobile/","App móvil: pantallas, cliente de la API, notificaciones push y configuración de compilación (eas.json)."),
 ("docs/documentacion/","Documentación del proyecto y diagramas."),
 ("render.yaml","Definición del despliegue en Render (web service y base de datos)."),
], "ids")}
"""
write("MediQs - Diseño de arquitectura", ficha("MediQs - Diseño de arquitectura", body))
