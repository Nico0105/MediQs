// ======================================================
// Historial clínico consolidado (montado en /api)
//   - GET /patients/:id/history → staff
// Reúne en una sola respuesta todo lo del paciente: datos
// personales, cirugías (con timeline, checklist y controles
// postoperatorios), síntomas, alertas clínicas (con su
// validación médica) y emails enviados. El portal del paciente reutiliza el mismo
// armado vía buildPatientHistory().
// ======================================================
import { Router } from "express";
import { prisma } from "../lib/prisma.js";
import { requireAuth, requirePermission } from "../middleware/auth.js";
import { ALERT_INCLUDE } from "./alerts.js";

const router = Router();

/**
 * Arma el historial clínico completo de un paciente.
 * Las consultas van en paralelo; todo se ordena cronológicamente
 * (lo más reciente primero).
 */
export async function buildPatientHistory(patientId: string, opts: { includeAlerts?: boolean } = {}) {
  const includeAlerts = opts.includeAlerts ?? true;
  const patient = await prisma.patient.findFirst({
    where: { id: patientId, deletedAt: null },
  });
  if (!patient) return null;

  const [surgeries, symptoms, emails, alerts] = await Promise.all([
    prisma.surgery.findMany({
      where: { patientId },
      orderBy: { scheduledAt: "desc" },
      include: {
        operatingRoom: true,
        history: { orderBy: { createdAt: "desc" } },
        checklistItems: { orderBy: { order: "asc" } },
        postopRecords: {
          orderBy: { createdAt: "desc" },
          include: { createdByUser: { select: { fullName: true } } },
        },
      },
    }),
    prisma.symptomReport.findMany({
      where: { patientId },
      orderBy: { reportedAt: "desc" },
    }),
    // Emails de sus cirugías y los dirigidos directamente al paciente (mensajes del médico).
    prisma.emailLog.findMany({
      where: { OR: [{ surgery: { patientId } }, { patientId }] },
      orderBy: { createdAt: "desc" },
    }),
    // Alertas clínicas: pendientes primero, luego las validadas (más recientes primero).
    includeAlerts
      ? prisma.clinicalAlert.findMany({
          where: { patientId },
          orderBy: [{ status: "asc" }, { createdAt: "desc" }],
          take: 50,
          include: ALERT_INCLUDE,
        })
      : Promise.resolve([]),
  ]);

  // Medicación vigente: la del control postoperatorio más reciente de cada cirugía.
  const medication = surgeries
    .map((s) => {
      const last = s.postopRecords.find((r) => r.medication);
      return last ? { procedure: s.procedure, medication: last.medication } : null;
    })
    .filter((m): m is { procedure: string; medication: string | null } => m !== null);

  return { patient, surgeries, symptoms, alerts, medication, emails };
}

/** Historial clínico completo (vista consolidada del staff). */
router.get("/patients/:id/history", requireAuth, requirePermission("clinica:ver"), async (req, res, next) => {
  try {
    const history = await buildPatientHistory(req.params.id);
    if (!history) return res.status(404).json({ error: "Paciente no encontrado" });
    res.json(history);
  } catch (e) { next(e); }
});

export default router;
