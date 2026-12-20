// ======================================================
// Datos de demostración (lib/demo-data.ts)
// Arma un escenario completo para probar y presentar MediQs:
// pacientes, cirugías en todos los estados (el tablero de hoy
// queda con cirugías en curso), checklist, síntomas, alertas
// clínicas (pendientes y ya validadas), controles postoperatorios,
// turnos, mensajes del médico y consultas a recepción.
//
// Todas las cirugías son de oftalmología y tienen fecha desde el día
// de la presentación (21/12/2026) en adelante: "hoy" es el día en que se
// reinician los datos, pero nunca antes de esa fecha.
// Los pacientes de demostración se identifican por su DNI (lista
// DEMO_PATIENTS); el reinicio borra sólo esos pacientes y todo lo
// suyo, sin tocar datos cargados por los usuarios.
// Sus emails usan el dominio de prueba @mediqs.local, por lo que
// el módulo de email los registra como "omitidos" (no gasta envíos).
// ======================================================
import type { AppRole, SurgeryStatus } from "@prisma/client";
import { prisma } from "./prisma.js";
import { nextSurgeryCode } from "./surgery-code.js";

/** DNI del paciente vinculado al usuario paciente@mediqs.local (seed). */
export const DEMO_APP_PATIENT_DNI = "30111222";

type DemoPatient = {
  dni: string; firstName: string; lastName: string; email: string; phone: string;
  birth: string; bloodType: string; allergies?: string; address: string;
};

export const DEMO_PATIENTS: DemoPatient[] = [
  { dni: "30111222", firstName: "Juan", lastName: "Pérez", email: "paciente@mediqs.local", phone: "11 5555-0000", birth: "1958-03-14", bloodType: "A+", address: "Av. Rivadavia 4520, CABA" },
  { dni: "27444901", firstName: "María", lastName: "González", email: "maria.gonzalez@mediqs.local", phone: "11 4732-1180", birth: "1951-07-02", bloodType: "0+", allergies: "Penicilina", address: "Calle 12 N° 845, La Plata" },
  { dni: "33918275", firstName: "Carlos", lastName: "Rodríguez", email: "carlos.rodriguez@mediqs.local", phone: "11 6120-4471", birth: "1987-11-21", bloodType: "B+", address: "Mitre 1550, San Martín" },
  { dni: "29655013", firstName: "Ana", lastName: "Martínez", email: "ana.martinez@mediqs.local", phone: "11 3398-2264", birth: "1982-05-09", bloodType: "A-", address: "Belgrano 320, Morón" },
  { dni: "25102887", firstName: "Roberto", lastName: "Fernández", email: "roberto.fernandez@mediqs.local", phone: "11 5021-7735", birth: "1976-01-30", bloodType: "0-", address: "Av. San Martín 2210, Caseros" },
  { dni: "38220764", firstName: "Lucía", lastName: "Romero", email: "lucia.romero@mediqs.local", phone: "11 6834-9902", birth: "1995-09-17", bloodType: "AB+", address: "Lavalle 987, CABA" },
  { dni: "22871530", firstName: "Jorge", lastName: "Silva", email: "jorge.silva@mediqs.local", phone: "11 4471-3356", birth: "1969-12-05", bloodType: "A+", allergies: "Ibuprofeno", address: "Pueyrredón 455, Ramos Mejía" },
  { dni: "31507449", firstName: "Valeria", lastName: "Torres", email: "valeria.torres@mediqs.local", phone: "11 5907-6623", birth: "1962-04-26", bloodType: "B-", address: "Alsina 1203, Quilmes" },
  { dni: "40118392", firstName: "Diego", lastName: "López", email: "diego.lopez@mediqs.local", phone: "11 6650-1847", birth: "1999-02-11", bloodType: "0+", address: "Sarmiento 76, Villa Lynch" },
  { dni: "35780261", firstName: "Sofía", lastName: "Castro", email: "sofia.castro@mediqs.local", phone: "11 4128-5590", birth: "1990-08-03", bloodType: "A+", address: "Corrientes 3344, CABA" },
  { dni: "26934118", firstName: "Pablo", lastName: "Medina", email: "pablo.medina@mediqs.local", phone: "11 3765-2208", birth: "1973-10-19", bloodType: "AB-", address: "Moreno 640, Tigre" },
];

/** Primer día en que puede haber cirugías de demostración (presentación del proyecto). */
const FIRST_DEMO_DAY = new Date(2026, 11, 21);

/** Día base del escenario: hoy, o el 21/12/2026 si todavía no llegó. */
function baseDay(): Date {
  const today = new Date();
  today.setHours(0, 0, 0, 0);
  return today < FIRST_DEMO_DAY ? new Date(FIRST_DEMO_DAY) : today;
}

/** Fecha relativa al día base: `day` días después, a la hora indicada (hora local del servidor). */
function at(day: number, hour: number, minute = 0): Date {
  const d = baseDay();
  d.setDate(d.getDate() + day);
  d.setHours(hour, minute, 0, 0);
  return d;
}
const plusMin = (d: Date, min: number) => new Date(d.getTime() + min * 60_000);

/** Orden en que se recorren los estados (cancelada aparte). */
const FLOW: SurgeryStatus[] = ["programada", "en_quirofano", "esperando_en_sala", "postoperatorio", "alta"];

/** Procedimiento que identifica la versión actual del escenario (ver ensureDemoData). */
const DEMO_MARKER = "Trabeculectomía";

type Staff = Record<Exclude<AppRole, "paciente">, string>;

/** Borra los pacientes de demostración y todo lo que depende de ellos. */
async function wipeDemo() {
  const patients = await prisma.patient.findMany({
    where: { documentId: { in: DEMO_PATIENTS.map((p) => p.dni) } },
    select: { id: true },
  });
  const ids = patients.map((p) => p.id);
  if (ids.length === 0) return;
  const surgeryIds = (await prisma.surgery.findMany({ where: { patientId: { in: ids } }, select: { id: true } })).map((s) => s.id);
  await prisma.$transaction([
    prisma.clinicalAlert.deleteMany({ where: { patientId: { in: ids } } }),
    prisma.patientInquiry.deleteMany({ where: { patientId: { in: ids } } }),
    prisma.patientMessage.deleteMany({ where: { patientId: { in: ids } } }),
    prisma.symptomReport.deleteMany({ where: { patientId: { in: ids } } }),
    prisma.emailLog.deleteMany({ where: { OR: [{ patientId: { in: ids } }, { surgeryId: { in: surgeryIds } }] } }),
    prisma.appointment.deleteMany({ where: { patientId: { in: ids } } }),
    // Historial, checklist y controles se borran en cascada con la cirugía.
    prisma.surgery.deleteMany({ where: { id: { in: surgeryIds } } }),
    // El paciente vinculado a la cuenta de la app se conserva (sólo se limpian sus datos).
    prisma.patient.deleteMany({ where: { id: { in: ids }, documentId: { not: DEMO_APP_PATIENT_DNI } } }),
  ]);
  // Los contadores de códigos vuelven al mayor número en uso, así los códigos
  // de demostración no crecen con cada reinicio (nunca se repite uno existente).
  await prisma.$executeRaw`
    UPDATE "SurgeryCodeCounter" c SET "last" = COALESCE((
      SELECT MAX(CAST(SPLIT_PART(s."publicCode", '-', 2) AS INTEGER)) FROM "Surgery" s
      WHERE SPLIT_PART(s."publicCode", '-', 1) = c."prefix"), 0)`;
}

async function staffIds(): Promise<Staff> {
  const roles: Staff = { admin: "", jefe_quirofano: "", medico: "", enfermero: "", recepcionista: "", administrativo: "" };
  for (const role of Object.keys(roles) as (keyof Staff)[]) {
    const u = await prisma.user.findFirst({ where: { roles: { some: { role } }, active: true }, orderBy: { createdAt: "asc" } });
    if (!u) throw new Error(`Falta un usuario con rol ${role}: ejecutá primero el seed.`);
    roles[role] = u.id;
  }
  return roles;
}

async function rooms() {
  const ensure = (code: string, name: string) =>
    prisma.operatingRoom.upsert({ where: { code }, update: {}, create: { code, name, floor: "PB" } });
  return { Q1: await ensure("Q1", "Quirófano 1"), Q2: await ensure("Q2", "Quirófano 2"), Q3: await ensure("Q3", "Quirófano 3") };
}

type SurgerySpec = {
  dni: string; procedure: string; surgeon: string; room: "Q1" | "Q2" | "Q3";
  scheduledAt: Date; status: SurgeryStatus; priority?: string; notes?: string;
  /** Cantidad de ítems del checklist tildados por el personal (por defecto, todos si ya avanzó). */
  checked?: number; patientChecked?: number; waitingRoom?: string;
};

/** Crea una cirugía con su historial de estados coherente, horarios y checklist. */
async function createSurgery(spec: SurgerySpec, patientId: string, roomId: string, staff: Staff) {
  const templates = await prisma.checklistTemplate.findMany({ where: { active: true }, orderBy: { order: "asc" } });
  const advanced = spec.status !== "programada" && spec.status !== "cancelada";
  const checked = spec.checked ?? (advanced ? templates.length : 0);
  const start = plusMin(spec.scheduledAt, 10);
  const end = plusMin(start, 45);

  // Historial: programada al crear (días antes) y luego cada paso hasta el estado actual.
  const history: { status: SurgeryStatus; changedBy: string; note?: string; createdAt: Date }[] = [
    { status: "programada", changedBy: staff.administrativo, createdAt: at(-14, 10) },
  ];
  if (spec.status === "cancelada") {
    history.push({ status: "cancelada", changedBy: staff.jefe_quirofano, note: "El paciente pidió reprogramar por motivos personales", createdAt: at(-1, 16) });
  } else {
    const steps = FLOW.slice(1, FLOW.indexOf(spec.status) + 1);
    const times: Record<string, Date> = {
      en_quirofano: start, esperando_en_sala: end, postoperatorio: plusMin(end, 30), alta: plusMin(end, 150),
    };
    for (const s of steps) {
      history.push({ status: s, changedBy: s === "alta" ? staff.medico : staff.enfermero, createdAt: times[s]! });
    }
  }

  return prisma.surgery.create({
    data: {
      publicCode: await nextSurgeryCode(spec.procedure),
      patientId,
      operatingRoomId: roomId,
      procedure: spec.procedure,
      surgeonName: spec.surgeon,
      scheduledAt: spec.scheduledAt,
      status: spec.status,
      priority: spec.priority ?? "normal",
      notes: spec.notes,
      startedAt: advanced ? start : null,
      endedAt: FLOW.indexOf(spec.status) >= 2 ? end : null,
      waitingRoom: spec.status === "esperando_en_sala" ? spec.waitingRoom ?? "1" : null,
      createdAt: at(-14, 10),
      history: { create: history },
      checklistItems: {
        create: templates.map((t, i) => ({
          label: t.label,
          order: t.order,
          checked: i < checked,
          checkedAt: i < checked ? at(-1, 11) : null,
          checkedBy: i < checked ? staff.enfermero : null,
          patientChecked: i < (spec.patientChecked ?? checked),
          patientCheckedAt: i < (spec.patientChecked ?? checked) ? at(-2, 20) : null,
        })),
      },
    },
  });
}

/**
 * Crea el escenario de demostración completo. Si ya existían datos de
 * demostración, primero los borra (reinicio). Devuelve un resumen.
 */
export async function resetDemoData() {
  await wipeDemo();
  const staff = await staffIds();
  const room = await rooms();

  // Plantilla del checklist (por si la base está vacía).
  if ((await prisma.checklistTemplate.count()) === 0) {
    await prisma.checklistTemplate.createMany({
      data: ["Ayuno realizado", "Estudios entregados", "Consentimiento firmado", "Medicación suspendida", "Higiene realizada", "Acompañante confirmado"]
        .map((label, i) => ({ label, order: i + 1 })),
    });
  }

  // ---- Pacientes
  const appUser = await prisma.user.findUnique({ where: { email: "paciente@mediqs.local" } });
  const pid: Record<string, string> = {};
  for (const p of DEMO_PATIENTS) {
    const data = {
      firstName: p.firstName, lastName: p.lastName, email: p.email, phone: p.phone,
      birthDate: new Date(`${p.birth}T12:00:00`), bloodType: p.bloodType, allergies: p.allergies ?? null,
      address: p.address, deletedAt: null,
    };
    const row = await prisma.patient.upsert({
      where: { documentId: p.dni },
      update: data,
      create: { ...data, documentId: p.dni, userId: p.dni === DEMO_APP_PATIENT_DNI ? appUser?.id : undefined },
    });
    pid[p.dni] = row.id;
  }

  const S = async (spec: SurgerySpec) => createSurgery(spec, pid[spec.dni]!, room[spec.room].id, staff);
  const DR = "Dr. Martín Ruiz";
  const BEN = "Dra. Paula Benítez";
  const VID = "Dr. Hernán Vidal";

  // ---- Cirugías (todas de oftalmología, desde el día base en adelante).
  // Día base: una en cada etapa del circuito; el tablero de la sala muestra 5 códigos.
  const juanHoy = await S({ dni: "30111222", procedure: "Facoemulsificación ojo derecho", surgeon: DR, room: "Q1", scheduledAt: at(0, 13), status: "programada", checked: 4, patientChecked: 3, notes: "Catarata senil. Lente intraocular +21,5 D." });
  const diego = await S({ dni: "40118392", procedure: "Chalazión (exéresis)", surgeon: BEN, room: "Q3", scheduledAt: at(0, 6, 30), status: "alta", notes: "Cirugía ambulatoria con anestesia local." });
  const jorge = await S({ dni: "22871530", procedure: "Retinopexia por desprendimiento de retina", surgeon: DR, room: "Q1", scheduledAt: at(0, 6, 30), status: "postoperatorio", priority: "alta" });
  const valeria = await S({ dni: "31507449", procedure: "Facoemulsificación ojo izquierdo", surgeon: DR, room: "Q2", scheduledAt: at(0, 6, 45), status: "postoperatorio" });
  const maria = await S({ dni: "27444901", procedure: "Vitrectomía posterior", surgeon: BEN, room: "Q2", scheduledAt: at(0, 7, 45), status: "postoperatorio", priority: "alta" });
  await S({ dni: "33918275", procedure: "Pterigión (exéresis con autoinjerto)", surgeon: VID, room: "Q3", scheduledAt: at(0, 7, 45), status: "esperando_en_sala", waitingRoom: "2" });
  await S({ dni: "29655013", procedure: DEMO_MARKER, surgeon: BEN, room: "Q2", scheduledAt: at(0, 9), status: "en_quirofano", notes: "Glaucoma de ángulo abierto sin control con medicación." });
  await S({ dni: "25102887", procedure: "Facoemulsificación ojo izquierdo", surgeon: VID, room: "Q3", scheduledAt: at(0, 10), status: "programada", checked: 6, notes: "Checklist completo: lista para ingresar al quirófano." });
  await S({ dni: "38220764", procedure: "Cross-linking corneal", surgeon: VID, room: "Q1", scheduledAt: at(0, 11, 30), status: "programada", checked: 2, notes: "Queratocono. Falta consentimiento firmado: el sistema no deja avanzar hasta completar el checklist." });
  // Próximos días y una cancelada.
  await S({ dni: "35780261", procedure: "Blefaroplastia superior", surgeon: VID, room: "Q2", scheduledAt: at(1, 9), status: "programada", checked: 3, patientChecked: 5 });
  await S({ dni: "26934118", procedure: "Queratoplastia penetrante", surgeon: BEN, room: "Q1", scheduledAt: at(3, 8), status: "programada", priority: "alta", notes: "Trasplante de córnea. Tejido asignado por el banco de ojos." });
  await S({ dni: "26934118", procedure: "Estrabismo (corrección)", surgeon: VID, room: "Q3", scheduledAt: at(2, 14), status: "cancelada" });
  await S({ dni: "30111222", procedure: "Capsulotomía YAG láser", surgeon: DR, room: "Q3", scheduledAt: at(30, 10), status: "programada", notes: "Control posterior a la cirugía de catarata del ojo izquierdo." });

  // ---- Controles postoperatorios
  await prisma.postopRecord.createMany({
    data: [
      { surgeryId: maria.id, status: "estable", evolution: "Sale de quirófano sin complicaciones. Posición boca abajo 48 h.", medication: "Colirio combinado c/4 h", compliance: true, createdBy: staff.enfermero, createdAt: at(0, 9, 10) },
      { surgeryId: jorge.id, status: "estable", evolution: "Retina aplicada. Gas intraocular, posición de cabeza indicada.", medication: "Colirio antibiótico y corticoide c/6 h", compliance: true, createdBy: staff.enfermero, createdAt: at(0, 8, 0) },
      { surgeryId: diego.id, status: "alta", evolution: "Sin sangrado. Párpado con leve edema esperable.", medication: "Pomada antibiótica c/8 h por 5 días", compliance: true, createdBy: staff.medico, createdAt: at(0, 9, 30) },
    ],
  });
  const valeriaCtrl = await prisma.postopRecord.create({
    data: { surgeryId: valeria.id, status: "con_complicaciones", evolution: "Presión intraocular elevada (28 mmHg).", medication: "Timolol 0,5% c/12 h", compliance: true, observations: "Edema corneal leve.", createdBy: staff.medico, createdAt: at(0, 8, 45) },
  });

  // ---- Síntomas reportados desde la app
  await prisma.symptomReport.createMany({
    data: [
      { patientId: pid["22871530"]!, surgeryId: jorge.id, symptoms: ["dolor", "vision_borrosa"], painLevel: 4, notes: "Veo borroso con el ojo operado.", reportedAt: at(0, 8, 20), createdAt: at(0, 8, 20) },
      { patientId: pid["31507449"]!, surgeryId: valeria.id, symptoms: ["ardor"], painLevel: 3, notes: "Me arde un poco el ojo.", reportedAt: at(0, 8, 30), createdAt: at(0, 8, 30) },
    ],
  });
  const jorgeAlerta = await prisma.symptomReport.create({
    data: { patientId: pid["22871530"]!, surgeryId: jorge.id, symptoms: ["dolor", "sangrado"], painLevel: 8, notes: "Me duele mucho el ojo y tengo un poco de sangre en el párpado.", reportedAt: at(0, 9, 15), createdAt: at(0, 9, 15) },
  });
  const diegoDolor = await prisma.symptomReport.create({
    data: { patientId: pid["40118392"]!, surgeryId: diego.id, symptoms: ["dolor", "inflamacion"], painLevel: 8, notes: "Se me pasó la anestesia y me duele el párpado.", reportedAt: at(0, 8, 40), createdAt: at(0, 8, 40) },
  });

  // ---- Alertas clínicas: dos pendientes para validar en vivo y dos ya validadas por el médico.
  await prisma.clinicalAlert.createMany({
    data: [
      { patientId: pid["22871530"]!, surgeryId: jorge.id, symptomReportId: jorgeAlerta.id, type: "dolor_intenso", message: "Dolor intenso reportado (8/10)", createdAt: at(0, 9, 15) },
      { patientId: pid["22871530"]!, surgeryId: jorge.id, symptomReportId: jorgeAlerta.id, type: "sangrado", message: "Sangrado reportado por el paciente", createdAt: at(0, 9, 15) },
      { patientId: pid["31507449"]!, surgeryId: valeria.id, postopRecordId: valeriaCtrl.id, type: "complicacion", message: "Control postoperatorio con complicaciones: Presión intraocular elevada (28 mmHg).", status: "confirmada", reviewedById: staff.medico, reviewedAt: at(0, 9), reviewNote: "Se indica timolol y control mañana a primera hora. Se llamó a la paciente.", createdAt: at(0, 8, 45) },
      { patientId: pid["40118392"]!, surgeryId: diego.id, symptomReportId: diegoDolor.id, type: "dolor_intenso", message: "Dolor intenso reportado (8/10)", status: "descartada", reviewedById: staff.medico, reviewedAt: at(0, 9, 5), reviewNote: "Dolor esperable al pasar la anestesia local. Paracetamol y compresas frías.", createdAt: at(0, 8, 40) },
    ],
  });

  // ---- Turnos
  await prisma.appointment.createMany({
    data: [
      { patientId: pid["35780261"]!, scheduledAt: at(0, 11), type: "prequirurgica", status: "confirmado", notes: "Traer estudios y fotos para la blefaroplastia." },
      { patientId: pid["31507449"]!, scheduledAt: at(1, 8, 30), type: "control", status: "confirmado", notes: "Control de presión intraocular." },
      { patientId: pid["27444901"]!, scheduledAt: at(1, 9), type: "control", status: "pendiente", notes: "Control del día siguiente (vitrectomía)." },
      { patientId: pid["22871530"]!, scheduledAt: at(1, 10), type: "control", status: "pendiente", notes: "Fondo de ojo." },
      { patientId: pid["30111222"]!, scheduledAt: at(1, 9, 30), type: "control", status: "pendiente", notes: "Control del día siguiente (ojo derecho)." },
      { patientId: pid["26934118"]!, scheduledAt: at(1, 12), type: "estudio", status: "pendiente", notes: "Topografía corneal y recuento endotelial." },
      { patientId: pid["38220764"]!, scheduledAt: at(2, 9, 30), type: "consulta", status: "pendiente", notes: "Reprogramar cross-linking si no se completa el checklist." },
      { patientId: pid["40118392"]!, scheduledAt: at(7, 11), type: "control", status: "pendiente", notes: "Control de párpado." },
      { patientId: pid["25102887"]!, scheduledAt: at(-6, 9), type: "prequirurgica", status: "completado", notes: "Biometría ocular." },
      { patientId: pid["26934118"]!, scheduledAt: at(-1, 15), type: "consulta", status: "cancelado", notes: "Reprogramado por el paciente." },
    ],
  });

  // ---- Mensajes del médico (se ven en la app del paciente)
  await prisma.patientMessage.createMany({
    data: [
      { patientId: pid["30111222"]!, authorId: staff.medico, body: "Juan, el día de la cirugía vení en ayunas de 6 horas y empezá hoy con las gotas antibióticas cada 6 horas en el ojo derecho.", emailStatus: "omitido", createdAt: at(-2, 12) },
      { patientId: pid["30111222"]!, authorId: staff.medico, body: "Vení con un acompañante: después de la cirugía no vas a poder manejar.", emailStatus: "omitido", createdAt: at(-1, 9) },
      { patientId: pid["22871530"]!, authorId: staff.medico, body: "Jorge, por el dolor y el sangrado te esperamos en la guardia oftalmológica. No te frotes el ojo.", emailStatus: "omitido", createdAt: at(0, 9, 30) },
    ],
  });

  // ---- Consultas a recepción (normal: 48 h, urgente: 24 h)
  await prisma.patientInquiry.createMany({
    data: [
      { patientId: pid["31507449"]!, surgeryId: valeria.id, subject: "Me sigue doliendo el ojo", body: "Siento presión en el ojo operado, ¿tengo que ir antes del control de mañana?", urgency: "urgente", dueAt: at(1, 9, 40), createdAt: at(0, 9, 40) },
      { patientId: pid["33918275"]!, subject: "Certificado para el trabajo", body: "¿Me pueden dar un certificado de reposo para presentar en mi trabajo?", urgency: "normal", dueAt: at(2, 9), createdAt: at(0, 9) },
      { patientId: pid["30111222"]!, surgeryId: juanHoy.id, subject: "¿Puedo tomar mi medicación de la presión?", body: "Tomo enalapril todas las mañanas, ¿lo tomo el día de la cirugía?", urgency: "normal", status: "respondida", dueAt: at(1, 10), reply: "Sí, tomalo con un sorbo de agua a la hora de siempre.", answeredById: staff.recepcionista, answeredAt: at(-1, 11), createdAt: at(-1, 10) },
    ],
  });

  return {
    pacientes: DEMO_PATIENTS.length,
    cirugias: await prisma.surgery.count({ where: { patientId: { in: Object.values(pid) } } }),
  };
}

/** Crea los datos de demostración sólo si todavía no existen (lo usa el seed). */
export async function ensureDemoData() {
  // Se regenera si falta o si es de una versión anterior del escenario.
  const exists = await prisma.surgery.count({ where: { procedure: DEMO_MARKER, patient: { documentId: DEMO_PATIENTS[3]!.dni } } });
  if (exists > 0) return null;
  return resetDemoData();
}
