// ======================================================
// Alertas clínicas (lib/alerts.ts)
// Genera alertas de posibles complicaciones postoperatorias a
// partir de:
//   - TODO reporte de síntomas del paciente: con signos de
//     alarma (dolor >= 8/10, fiebre o sangrado) genera una
//     alerta por cada uno; sin ellos, una alerta de
//     "síntomas reportados" para que el médico igual lo revise, o
//   - un control postoperatorio "con_complicaciones".
// Las alertas nacen "pendiente" y SÓLO las valida un médico
// (permiso "alertas:validar"): las confirma (requiere
// intervención) o las descarta, dejando registrado quién,
// cuándo y por qué. El sistema no diagnostica: la decisión
// clínica es siempre del médico.
// ======================================================
import type { AlertType } from "@prisma/client";
import { prisma } from "./prisma.js";
import { emit } from "./realtime.js";

/** Nombre legible de cada síntoma del catálogo. */
const SYMPTOM_TEXT: Record<string, string> = {
  dolor: "dolor", ardor: "ardor", vision_borrosa: "visión borrosa", fiebre: "fiebre",
  inflamacion: "inflamación", sangrado: "sangrado", otros: "otros",
};

/** Umbral de dolor (escala 0–10) a partir del cual se genera alerta. */
export const PAIN_ALERT_THRESHOLD = 8;

/** Avisa al panel que hay alertas nuevas (sin datos del paciente). */
function notifyPanel(count: number) {
  if (count > 0) emit("alert:new", { count });
}

/** Crea las alertas que correspondan a un reporte de síntomas recién cargado. */
export async function createAlertsForSymptomReport(report: {
  id: string;
  patientId: string;
  surgeryId: string | null;
  symptoms: string[];
  painLevel: number;
}) {
  const alerts: { type: AlertType; message: string }[] = [];
  if (report.painLevel >= PAIN_ALERT_THRESHOLD) {
    alerts.push({ type: "dolor_intenso", message: `Dolor intenso reportado (${report.painLevel}/10)` });
  }
  if (report.symptoms.includes("fiebre")) alerts.push({ type: "fiebre", message: "Fiebre reportada por el paciente" });
  if (report.symptoms.includes("sangrado")) alerts.push({ type: "sangrado", message: "Sangrado reportado por el paciente" });
  // Sin signos de alarma: igual llega al médico para que lo revise y responda.
  if (alerts.length === 0) {
    const list = report.symptoms.map((s) => SYMPTOM_TEXT[s] ?? s).join(", ");
    alerts.push({ type: "sintomas", message: `Síntomas reportados: ${list} (dolor ${report.painLevel}/10)` });
  }

  await prisma.clinicalAlert.createMany({
    data: alerts.map((a) => ({
      ...a,
      patientId: report.patientId,
      surgeryId: report.surgeryId,
      symptomReportId: report.id,
    })),
  });
  notifyPanel(alerts.length);
}

/** Crea una alerta si el control postoperatorio informa complicaciones. */
export async function createAlertForPostopRecord(record: {
  id: string;
  status: string;
  observations?: string | null;
  surgery: { id: string; patientId: string; procedure: string };
}) {
  if (record.status !== "con_complicaciones") return;
  await prisma.clinicalAlert.create({
    data: {
      type: "complicacion",
      message: `Control de "${record.surgery.procedure}" con complicaciones`,
      patientId: record.surgery.patientId,
      surgeryId: record.surgery.id,
      postopRecordId: record.id,
    },
  });
  notifyPanel(1);
}
