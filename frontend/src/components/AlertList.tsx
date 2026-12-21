// ======================================================
// Lista de alertas clínicas (components/AlertList.tsx)
// Muestra las alertas de posibles complicaciones
// postoperatorias. Las pendientes, si el usuario es MÉDICO
// (permiso "alertas:validar"), se pueden confirmar o
// descartar con una observación obligatoria. Las ya
// validadas muestran quién, cuándo y por qué.
// ======================================================
import { useState } from "react";
import { Link } from "react-router-dom";
import { api } from "../lib/api-client";
import { useAuth } from "../lib/auth-context";
import { can } from "../lib/permissions";
import { formatCode, formatDateTime } from "../lib/format";
import { toast } from "../lib/toast";
import { cn } from "../lib/cn";
import { Button } from "./ui/button";
import { FIELD_CLASSES } from "./ui/input";
import { SYMPTOM_LABEL } from "../lib/symptoms";
import type { ClinicalAlert } from "../lib/types";

const STATUS_STYLE: Record<ClinicalAlert["status"], { label: string; className: string }> = {
  pendiente: { label: "Pendiente de validación médica", className: "bg-rose-50 text-rose-700" },
  confirmada: { label: "Confirmada", className: "bg-amber-50 text-amber-800" },
  descartada: { label: "Descartada", className: "bg-slate-100 text-slate-600" },
};

function AlertItem({ alert, showPatient, onReviewed }: { alert: ClinicalAlert; showPatient: boolean; onReviewed: () => void }) {
  const { user } = useAuth();
  const canValidate = can(user?.roles, "alertas:validar");
  const [note, setNote] = useState("");
  const [busy, setBusy] = useState(false);
  const style = STATUS_STYLE[alert.status];

  async function review(decision: "confirmada" | "descartada") {
    setBusy(true);
    try {
      await api.patch(`/api/alerts/${alert.id}/review`, { decision, note });
      toast.success(decision === "confirmada" ? "Alerta confirmada" : "Alerta descartada");
      onReviewed();
    } catch (e) {
      toast.error(e);
    } finally {
      setBusy(false);
    }
  }

  return (
    <li className="rounded-2xl border border-slate-100 bg-white p-5">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <p className="text-sm font-medium text-slate-900">{alert.message}</p>
        <span className={cn("rounded-full px-2.5 py-0.5 text-xs", style.className)}>{style.label}</span>
      </div>
      <p className="mt-1 text-xs text-slate-500">
        {formatDateTime(alert.createdAt)}
        {showPatient && (
          <>
            {" · "}
            <Link className="text-blue-700 hover:underline" to={`/patients/${alert.patient.id}/history`}>
              {alert.patient.firstName} {alert.patient.lastName}
            </Link>
          </>
        )}
        {alert.surgery && <> · {alert.surgery.procedure} ({formatCode(alert.surgery.publicCode)})</>}
      </p>

      {alert.symptomReport && (
        <div className="mt-3 rounded-xl bg-slate-50 p-3 text-sm text-slate-700">
          <p>
            <span className="font-medium">Reporte del paciente:</span>{" "}
            {alert.symptomReport.symptoms.map((sym) => SYMPTOM_LABEL[sym] ?? sym).join(", ")} · Dolor {alert.symptomReport.painLevel}/10
          </p>
          {alert.symptomReport.notes ? (
            <p className="mt-1 italic text-slate-600">“{alert.symptomReport.notes}”</p>
          ) : (
            <p className="mt-1 text-xs text-slate-400">Sin comentarios del paciente.</p>
          )}
        </div>
      )}

      {alert.status !== "pendiente" && (
        <p className="mt-3 text-sm text-slate-600">
          Validada por <span className="font-medium">{alert.reviewedBy?.fullName ?? "—"}</span>
          {alert.reviewedAt && <> el {formatDateTime(alert.reviewedAt)}</>}: {alert.reviewNote}
        </p>
      )}

      {alert.status === "pendiente" && canValidate && (
        <div className="mt-4 space-y-3">
          <textarea
            className={cn(FIELD_CLASSES, "min-h-[70px]")}
            placeholder="Observación del médico (obligatoria): qué se decidió y por qué"
            value={note}
            maxLength={1000}
            onChange={(e) => setNote(e.target.value)}
          />
          <div className="flex gap-2">
            <Button size="sm" variant="destructive" disabled={busy || note.trim().length < 3} onClick={() => void review("confirmada")}>
              Confirmar (requiere intervención)
            </Button>
            <Button size="sm" variant="secondary" disabled={busy || note.trim().length < 3} onClick={() => void review("descartada")}>
              Descartar
            </Button>
          </div>
        </div>
      )}
      {alert.status === "pendiente" && !canValidate && (
        <p className="mt-3 text-xs text-slate-400">Sólo un médico puede validar esta alerta.</p>
      )}
    </li>
  );
}

export default function AlertList({
  alerts,
  showPatient = false,
  onReviewed,
  emptyText = "No hay alertas.",
}: {
  alerts: ClinicalAlert[];
  showPatient?: boolean;
  onReviewed: () => void;
  emptyText?: string;
}) {
  if (alerts.length === 0) return <p className="text-sm text-slate-400">{emptyText}</p>;
  return (
    <ul className="space-y-3">
      {alerts.map((a) => (
        <AlertItem key={a.id} alert={a} showPatient={showPatient} onReviewed={onReviewed} />
      ))}
    </ul>
  );
}
