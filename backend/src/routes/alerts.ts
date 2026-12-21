// ======================================================
// Rutas de alertas clínicas (/api/alerts)
//   - GET   /api/alerts?status=pendiente → personal clínico
//   - PATCH /api/alerts/:id/review      → SÓLO médico
// Responsable de validar: el médico. Revisa cada alerta
// generada automáticamente y la confirma (requiere
// intervención: llamar al paciente, adelantar control, etc.)
// o la descarta, con una observación obligatoria. Queda
// registrado quién y cuándo la validó.
// ======================================================
import { Router } from "express";
import { z } from "zod";
import { prisma } from "../lib/prisma.js";
import { emit } from "../lib/realtime.js";
import { requireAuth, requirePermission } from "../middleware/auth.js";
import { HttpError } from "../middleware/error.js";
import { notifyAlertReviewed } from "../lib/notifications.js";
import { sendAlertReview } from "../lib/email.js";

const router = Router();
router.use(requireAuth);

export const ALERT_INCLUDE = {
  patient: { select: { id: true, firstName: true, lastName: true, documentId: true, email: true } },
  surgery: { select: { id: true, procedure: true, publicCode: true } },
  reviewedBy: { select: { fullName: true } },
  // Lo que reportó el paciente (síntomas, dolor y su comentario).
  symptomReport: { select: { symptoms: true, painLevel: true, notes: true, reportedAt: true } },
} as const;

const listSchema = z.object({
  status: z.enum(["pendiente", "confirmada", "descartada"]).optional(),
});

/** Bandeja de alertas (por defecto, todas; más recientes primero). */
router.get("/", requirePermission("clinica:ver"), async (req, res, next) => {
  try {
    const { status } = listSchema.parse(req.query);
    const list = await prisma.clinicalAlert.findMany({
      where: status ? { status } : undefined,
      orderBy: { createdAt: "desc" },
      take: 200,
      include: ALERT_INCLUDE,
    });
    res.json(list);
  } catch (e) { next(e); }
});

const reviewSchema = z.object({
  decision: z.enum(["confirmada", "descartada"]),
  note: z.string().trim().min(3, "Indicá brevemente el motivo de la decisión").max(1000),
});

/** Validación médica de una alerta pendiente. */
router.patch("/:id/review", requirePermission("alertas:validar"), async (req, res, next) => {
  try {
    const { decision, note } = reviewSchema.parse(req.body);
    const alert = await prisma.clinicalAlert.findUnique({ where: { id: req.params.id } });
    if (!alert) throw new HttpError(404, "Alerta no encontrada");
    if (alert.status !== "pendiente") throw new HttpError(409, "La alerta ya fue validada");

    const updated = await prisma.clinicalAlert.update({
      where: { id: alert.id },
      data: { status: decision, reviewNote: note, reviewedById: req.user!.sub, reviewedAt: new Date() },
      include: ALERT_INCLUDE,
    });
    emit("alert:reviewed", { id: updated.id });
    // El paciente ve la respuesta en la app (Síntomas) y recibe una push.
    const doctorName = updated.reviewedBy?.fullName ?? "Tu médico";
    void notifyAlertReviewed(updated.patientId, doctorName);
    void sendAlertReview({
      patientId: updated.patientId,
      patientEmail: updated.patient.email,
      patientName: updated.patient.firstName,
      doctorName,
      alertMessage: updated.message,
      decision,
      note,
    });
    res.json(updated);
  } catch (e) { next(e); }
});

export default router;
