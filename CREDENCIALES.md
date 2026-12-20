# Credenciales de prueba — MediQs

Usuarios que crea `npm run seed` (en `backend/`), uno por rol, para probar qué puede
hacer cada uno. **Son sólo para desarrollo y demo:** en un entorno real hay que
cambiar las contraseñas o no correr el seed.

| Rol | Email | Contraseña | Qué puede hacer |
|-----|-------|-----------|-----------------|
| Administrador | `admin@mediqs.local` | `Admin123!` | Todo lo administrativo: usuarios y roles, pacientes, turnos, cirugías, estados, quirófanos, checklist, emails. Ve las alertas clínicas pero no las valida (es una decisión médica) |
| Jefe de quirófano | `jefe@mediqs.local` | `Jefe123!` | Pacientes, turnos, cirugías y su estado, quirófanos, configurar el checklist, seguimiento postoperatorio, auditoría de emails. Ve las alertas clínicas pero no las valida. No gestiona usuarios |
| Médico | `medico@mediqs.local` | `Medico123!` | Consulta todo el panel e historiales clínicos, marca el checklist, carga controles postoperatorios, **valida las alertas de complicaciones postoperatorias** (las confirma o descarta con una observación) y le deja mensajes a cada paciente desde su Historia (le llegan por email). No da de alta pacientes, turnos ni cirugías, ni cambia estados |
| Enfermero | `enfermero@mediqs.local` | `Enfermero123!` | Cambia el estado de las cirugías, marca el checklist, carga controles postoperatorios. No da de alta pacientes, turnos ni cirugías |
| Recepcionista | `recepcion@mediqs.local` | `Recepcion123!` | Alta y edición de pacientes; consulta turnos y el estado de las cirugías; responde las consultas que los pacientes envían desde la app. No ve historia clínica, no cambia estados ni gestiona usuarios |
| Administrativo | `administrativo@mediqs.local` | `Administrativo123!` | Pacientes, turnos y programación de cirugías, quirófanos, auditoría de emails; consulta información clínica. No cambia estados |
| Paciente | `paciente@mediqs.local` | `Paciente123!` | Sólo la app móvil (la web lo rechaza): sus datos, sus cirugías, su checklist (lectura), sus indicaciones y evolución, los mensajes de su médico, y registrar síntomas. Vinculado al paciente de prueba Juan Pérez (DNI 30111222), que tiene una cirugía programada (código `FAC-01`) |

**Autenticación del paciente (sólo app móvil):** cualquier paciente cargado ingresa
con el **email de su ficha + su DNI** (con o sin puntos) desde la app móvil. La web
es exclusiva del personal. Para el de prueba:
`paciente@mediqs.local` / DNI `30111222`. Si el paciente todavía no tenía cuenta,
se crea automáticamente en el primer ingreso (rol `paciente`). Hay un límite de 10
intentos cada 15 minutos y la sesión (JWT) dura 7 días.

**Familiares:** no tienen cuenta. Siguen la cirugía en la pantalla pública
`http://localhost:3000/board` (o en la app móvil sin iniciar sesión) con el código
de seguimiento que se les entrega impreso en el ingreso, por ejemplo `FAC-01`. Esa
pantalla muestra **sólo el código de seguimiento** (nunca nombre, DNI ni
procedimiento), en cumplimiento de la Ley 25.326.

La matriz completa de permisos está en `backend/src/middleware/auth.ts`
(`PERMISSIONS`) y su espejo para la interfaz en `frontend/src/lib/permissions.ts`.

## Datos de demostración

Al iniciar, el servidor carga (una sola vez) 11 pacientes de prueba con 13 cirugías
repartidas en todas las etapas, con fechas relativas al día de hoy:

| Código | Paciente | Estado |
|---|---|---|
| FAC-02 | Juan Pérez (`paciente@mediqs.local`) | Programada hoy 15:00, checklist 4/6 |
| COL-01 | Ana Martínez | En quirófano |
| SEP-01 | Carlos Rodríguez | En sala de recuperación (Sala 2) |
| VIT-01 | María González | Postoperatorio (hoy) |
| ART-01 | Roberto Fernández | Programada, checklist completo (se puede avanzar) |
| RIN-01 | Lucía Romero | Programada, checklist incompleto (bloqueada) |
| HER-01 | Jorge Silva | Postoperatorio, **2 alertas pendientes** (dolor 8/10 y fiebre) |
| FAC-03 | Valeria Torres | Postoperatorio con complicaciones, consulta urgente |
| AMI-01 | Diego López | Alta |
| COR-01 / TIR-01 | Sofía Castro / Pablo Medina | Programadas próximos días |

Además hay turnos, mensajes del médico y consultas. Los mails a direcciones
`@mediqs.local` no se envían (quedan como «omitido» en el registro).

Para volver a dejar todo como al principio y acomodar las fechas al día actual,
el administrador usa **Usuarios → Reiniciar datos de demostración**. No toca
pacientes ni cirugías cargados a mano.
