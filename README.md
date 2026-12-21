# MediQs — Sistema de Seguimiento de Cirugías Especializadas

> Nombre oficial del proyecto: **MediQs** (anteriormente "SSC"). Tiempo real: **Socket.IO** (no se usa Pusher).

Monorepo con tres proyectos independientes:

- **`backend/`** — API REST + WebSocket (Node.js + Express + TypeScript + Prisma + PostgreSQL)
- **`frontend/`** — Plataforma web (panel del staff + portal del paciente + pantalla pública) — React + Vite + Tailwind
- **`mediqs-mobile/`** — App móvil del paciente y familiares (React Native + Expo)

## Tecnologías y APIs

| Capa | Tecnología |
|------|-----------|
| Frontend web | React 18 + TypeScript + Vite + Tailwind |
| Backend | Node.js + Express + TypeScript |
| Base de datos | PostgreSQL + Prisma ORM |
| Mobile | React Native + Expo |
| Autenticación | JWT (renovación de token + sesión segura en mobile) |
| Tiempo real | **Socket.IO** (panel interno y pantalla pública) |
| Notificaciones push | **Firebase Cloud Messaging** (web y mobile) |
| Emails transaccionales | **Brevo API** (plan gratuito, con auditoría en base de datos) |

> Flujo completo de notificaciones: [`docs/NOTIFICACIONES.md`](docs/NOTIFICACIONES.md)

## Inicio rápido

### 1. Pre-requisitos
- Node.js 20+
- PostgreSQL 15+ (instalado localmente, **o** Docker Desktop — ver opción B abajo)
- VSCode (recomendado)

### 2. Base de datos
Elegí una opción:

**Opción A — Docker (la más rápida, no requiere instalar PostgreSQL):**
```bash
docker run -d --name mediqs-postgres \
  -e POSTGRES_USER=mediqs_user \
  -e POSTGRES_PASSWORD=mediqs_pass_segura \
  -e POSTGRES_DB=mediqs_db \
  -p 5432:5432 \
  postgres:16-alpine
```
Con esto el `DATABASE_URL` por defecto de `backend/.env.example` ya funciona sin editar nada.
El contenedor persiste los datos mientras no se borre (`docker rm mediqs-postgres`); para
volver a arrancarlo en otra sesión alcanza con `docker start mediqs-postgres`.

**Opción B — PostgreSQL instalado localmente:** ver el paso 2 de
[`backend/README.md`](backend/README.md) (creación manual de usuario y base con `psql`).

### 3. Levantar el backend
Ver instrucciones completas en [`backend/README.md`](backend/README.md).

```bash
cd backend
npm install
cp .env.example .env       # con la Opción A no hace falta editar nada
npx prisma migrate deploy  # aplica las migraciones ya versionadas del repo
npm run seed               # crea un usuario por rol (ver CREDENCIALES.md)
npm run dev                # http://localhost:4000
```

### 4. Levantar el frontend (en otra terminal)
Ver instrucciones completas en [`frontend/README.md`](frontend/README.md).

```bash
cd frontend
npm install
cp .env.example .env
npm run dev                # http://localhost:3000
```

### 5. Probar
1. Abrí `http://localhost:3000/auth` y entrá con `admin@mediqs.local` / `Admin123!` (el resto de los usuarios por rol están en [`CREDENCIALES.md`](CREDENCIALES.md))
2. Cargá un paciente en `/patients`
3. Creá una cirugía en `/surgeries`
4. Abrí `/board` en otra ventana → avanzá el estado de la cirugía desde el detalle y verás la actualización en tiempo real.

### 6. App móvil (opcional)
```bash
cd mediqs-mobile
npm install
npm start                  # Expo; escanear el QR con Expo Go
```
> Usa **Expo SDK 58** (Expo Go de Play Store / App Store). El celular y la PC tienen que estar
> en la misma red Wi‑Fi; la app detecta sola la IP de la PC y se conecta al backend en el
> puerto 4000. El paciente ingresa con el **email de su ficha + su DNI**. Es el único
> canal del paciente: la web es sólo para el personal.
> Detalle y solución de problemas: [`mediqs-mobile/README.md`](mediqs-mobile/README.md).

## Arquitectura

```
┌──────────────────┐    HTTP/REST + JWT     ┌──────────────────┐
│   Frontend web   │ ─────────────────────► │                  │
│   (React+Vite)   │ ◄────────────────────  │   Backend        │
│   localhost:3000 │     WebSocket (RT)     │   (Express)      │
└──────────────────┘                        │   localhost:4000 │
┌──────────────────┐    HTTP (API pública)  │                  │
│   App móvil      │ ─────────────────────► │                  │
│   (Expo)         │                        └────────┬─────────┘
└──────────────────┘                                 │ Prisma
                                                     ▼
                                            ┌──────────────────┐
                                            │   PostgreSQL     │
                                            │   localhost:5432 │
                                            └──────────────────┘
```

## Modelos de datos
- `User` + `UserRole` (admin · jefe_quirofano · medico · enfermero · recepcionista · administrativo · **paciente**)
- `Patient` (con soft delete y vínculo opcional a una cuenta de acceso propia)
- `OperatingRoom`
- `Surgery` + `SurgeryStatusHistory` (timeline de cambios de estado)
- `Appointment` (turnos: consulta · prequirúrgica · control · estudio)
- `ChecklistTemplate` + `SurgeryChecklistItem` (checklist preoperatorio configurable)
- `SymptomReport` (registro diario de síntomas del paciente)
- `PostopRecord` (controles del seguimiento postoperatorio)
- `PatientMessage` (mensajes del médico a cada paciente)
- `ClinicalAlert` (alertas de complicaciones postoperatorias, validadas por el médico)
- `PatientInquiry` (consultas del paciente a recepción)
- `FcmToken` (dispositivos registrados para push) + `EmailLog` (auditoría de emails)

## Flujo de estados de una cirugía

El backend valida cada transición (no se pueden saltear ni revertir etapas):

```
programada → en_quirofano → esperando_en_sala (N) → postoperatorio → alta
     │
     └──► cancelada   (sólo mientras está programada)
```

**Ningún avance es posible con el checklist preoperatorio incompleto**: si falta
marcar algún ítem, el backend rechaza el cambio de estado (409) indicando cuáles
faltan, y la pantalla de detalle deshabilita los botones y los lista. Se controla
en cada paso, así que desmarcar un ítem después también frena el flujo. Cancelar
una cirugía programada sigue permitido sin checklist.

Al entrar a quirófano se registra `startedAt`. Al salir, el paso a
"Esperando en sala" **exige el número de sala** (`waitingRoom`), se registra
`endedAt` y la pantalla de familiares muestra "Esperando en sala N".

## Roles y permisos

| Acción                            | admin | jefe | médico | enfermero | recepción | administrativo | paciente |
|-----------------------------------|:-----:|:----:|:------:|:---------:|:---------:|:--------------:|:--------:|
| Ver panel interno                 |  ✔    |  ✔   |  ✔     |  ✔        |  ✔        |  ✔             |          |
| Alta/edición de pacientes         |  ✔    |  ✔   |        |           |  ✔        |  ✔             |          |
| Alta/edición de turnos            |  ✔    |  ✔   |        |           |           |  ✔             |          |
| Alta/edición de cirugías          |  ✔    |  ✔   |        |           |           |  ✔             |          |
| Cambiar estado de cirugía         |  ✔    |  ✔   |        |  ✔        |           |                |          |
| Ver historial clínico             |  ✔    |  ✔   |  ✔     |  ✔        |           |  ✔             | sólo el propio |
| Marcar checklist / cargar síntomas|  ✔    |  ✔   |  ✔     |  ✔        |           |  ✔             | síntomas propios |
| Configurar plantilla de checklist |  ✔    |  ✔   |        |           |           |                |          |
| Cargar control postoperatorio     |  ✔    |  ✔   |  ✔     |  ✔        |           |                |          |
| Dejar mensajes al paciente (email)|  ✔    |      |  ✔     |           |           |                | los lee en su portal |
| Ver alertas clínicas              |  ✔    |  ✔   |  ✔     |  ✔        |           |  ✔             |          |
| **Validar alertas clínicas**      |       |      |  ✔     |           |           |                |          |
| Responder consultas del paciente  |  ✔    |      |        |           |  ✔        |  ✔             | las envía desde la app |
| Auditoría de emails               |  ✔    |  ✔   |        |           |           |  ✔             |          |
| Gestión de usuarios               |  ✔    |      |        |           |           |                |          |

La matriz vive en un solo lugar: `backend/src/middleware/auth.ts` (`PERMISSIONS`), con
su espejo para la interfaz en `frontend/src/lib/permissions.ts`. Usuarios de prueba
de cada rol: [`CREDENCIALES.md`](CREDENCIALES.md).

El **rol paciente** usa sólo la app móvil (la web lo rechaza):
ve sus datos, sus cirugías, su checklist (lectura), sus indicaciones y evolución,
y registra síntomas. No administra pacientes ni edita cirugías.

### Autenticación

- **Personal del hospital:** email + contraseña (cuentas creadas por el administrador; no hay registro público).
- **Paciente:** **email registrado en su ficha + DNI**, sólo desde la app móvil (la web es
  exclusiva del personal). En el primer ingreso se le crea la cuenta con rol `paciente`.
- Todos: JWT de 7 días, límite de 10 intentos fallidos por IP cada 15 minutos, contraseñas con bcrypt.

### Pantalla de la sala de espera (familiares)

Los **familiares no tienen cuenta**: la pantalla `/board` y el tablero de la app móvil son públicos y
muestran **únicamente el código de seguimiento** de cada cirugía (ej. `CAT-01`, impreso en el comprobante
que se entrega al familiar en el ingreso), el quirófano o la sala y la etapa. **Nunca** se muestran
nombre, apellido, DNI ni procedimiento (Ley 25.326).

### Alertas de complicaciones postoperatorias: quién las valida

El sistema genera automáticamente una alerta **pendiente** por **cada reporte de síntomas** del
paciente: si trae signos de alarma (dolor ≥ 8/10, fiebre o sangrado) genera una alerta por cada uno, y
si no, una alerta de "síntomas reportados". También cuando un control postoperatorio queda "con
complicaciones". Cuando el médico responde, al paciente le llega un mail y lo ve en la app. **Las valida el
médico** (permiso `alertas:validar`, pantalla **Alertas** o pestaña Alertas de la historia clínica):
la **confirma** (requiere intervención) o la **descarta**, con una observación obligatoria; queda
registrado quién y cuándo. El sistema no diagnostica: sólo avisa.

## Marco legal (datos de salud)

- **Ley 25.326 de Protección de Datos Personales:** los datos de salud son *datos sensibles*. MediQs
  aplica minimización (la pantalla pública sólo muestra el código), control de acceso por rol,
  contraseñas con hash, JWT con vencimiento, HTTPS en producción y baja lógica de pacientes.
- **Ley 26.529 de Derechos del Paciente e Historia Clínica:** confidencialidad e integridad de la
  historia clínica y acceso del paciente a su información. MediQs registra quién y cuándo hace cada
  cambio (historial de estados, checklist, controles, validación de alertas) y el paciente consulta
  su propia información desde su portal.

Detalle en [`docs/documentacion/MediQs - Marco legal.pdf`](docs/documentacion/).

## Funcionalidades principales

- Gestión de pacientes, cirugías (con máquina de estados), quirófanos y turnos
- **Checklist preoperatorio configurable** por cirugía, con trazabilidad
- **Registro de síntomas** diario del paciente (web y mobile)
- **Seguimiento postoperatorio** con controles clínicos e historial cronológico
- **Historial clínico consolidado** con alertas automáticas **validadas por el médico**
- **Mensajes del médico al paciente**: hilo individual en la historia de cada paciente; cada mensaje le llega por email y lo ve en la app
- **App del paciente** (React Native + Expo, login con email + DNI y JWT persistido)
- Dashboard, pantalla pública para familiares y actualización en tiempo real (Socket.IO)
- **Notificaciones push** (FCM) y **emails automáticos** (Brevo) con recordatorios 48/24 h

## Documentación adicional
- [`docs/documentacion/`](docs/documentacion/) — documentación académica en PDF (propuesta PL04, viabilidad, casos de uso, RF/RNF, DER, clases, componentes, Gantt, FODA, mapa de empatía, marco legal) y diagramas como archivos sueltos.
- [`docs/NOTIFICACIONES.md`](docs/NOTIFICACIONES.md) — flujo completo de Socket.IO + FCM + Brevo y su configuración.
- [`docs/AUDITORIA.md`](docs/AUDITORIA.md) — informe de auditoría técnica de la primera etapa.

## Próximos pasos sugeridos
- Exportación PDF del historial clínico
- Métricas y reportes
- Tests automatizados + CI
