// ======================================================
// Consultas de pacientes (pages/Inquiries.tsx)
// Bandeja de recepción: las consultas que los pacientes envían
// desde la app MediQs. Urgentes: respuesta en 24 h; normales:
// en 48 h. Las pendientes se ordenan por vencimiento y se marca
// el plazo vencido. Al responder, al paciente le llega un email
// y una notificación push (POST /api/inquiries/:id/reply).
// Ven esta pantalla: recepción, administrativo y admin.
// ======================================================
import { useState } from "react";
import { Link } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { Clock, MessageSquareReply } from "lucide-react";
import { api, getErrorMessage } from "../lib/api-client";
import { useRealtime } from "../hooks/use-realtime";
import { formatCode, formatDateTime } from "../lib/format";
import { toast } from "../lib/toast";
import { cn } from "../lib/cn";
import { Card } from "../components/ui/card";
import { Button } from "../components/ui/button";
import { FIELD_CLASSES } from "../components/ui/input";
import { ErrorAlert } from "../components/ui/alert";
import { FilterPills, type FilterOption } from "../components/ui/filter-pills";
import { PageHeader } from "../components/ui/page-header";
import { Skeleton } from "../components/ui/skeleton";

interface Inquiry {
  id: string;
  subject: string;
  body: string;
  urgency: "normal" | "urgente";
  status: "pendiente" | "respondida";
  dueAt: string;
  reply: string | null;
  answeredAt: string | null;
  createdAt: string;
  surgery: { id: string; procedure: string; publicCode: string } | null;
  answeredBy: { fullName: string } | null;
  patient: { id: string; firstName: string; lastName: string; documentId: string; phone: string | null; email: string | null };
}

type Filter = "pendiente" | "respondida" | "todas";
const EVENTS = ["inquiry:new", "inquiry:answered"] as const;

function InquiryItem({ q, onAnswered }: { q: Inquiry; onAnswered: () => void }) {
  const [reply, setReply] = useState("");
  const [busy, setBusy] = useState(false);
  const urgent = q.urgency === "urgente";
  const pending = q.status === "pendiente";
  const overdue = pending && new Date(q.dueAt) < new Date();

  async function send() {
    setBusy(true);
    try {
      await api.post(`/api/inquiries/${q.id}/reply`, { reply: reply.trim() });
      toast.success("Respuesta enviada al paciente (email y notificación)");
      onAnswered();
    } catch (e) {
      toast.error(e);
    } finally {
      setBusy(false);
    }
  }

  return (
    <li className={cn("rounded-2xl border bg-white p-5", pending && urgent ? "border-rose-200" : "border-slate-100")}>
      <div className="flex flex-wrap items-center justify-between gap-2">
        <p className="text-sm font-medium text-slate-900">{q.subject}</p>
        <div className="flex gap-2">
          <span className={cn("rounded-full px-2.5 py-0.5 text-xs", urgent ? "bg-rose-50 text-rose-700" : "bg-blue-50 text-blue-700")}>
            {urgent ? "Urgente · 24 h" : "Normal · 48 h"}
          </span>
          <span className={cn("rounded-full px-2.5 py-0.5 text-xs", pending ? "bg-amber-50 text-amber-800" : "bg-emerald-50 text-emerald-700")}>
            {pending ? "Pendiente" : "Respondida"}
          </span>
        </div>
      </div>
      <p className="mt-1 text-xs text-slate-500">
        {formatDateTime(q.createdAt)} ·{" "}
        <Link className="text-blue-700 hover:underline" to={`/patients/${q.patient.id}/history`}>
          {q.patient.firstName} {q.patient.lastName}
        </Link>
        {q.patient.phone && <> · Tel. {q.patient.phone}</>}
        {q.surgery && <> · {q.surgery.procedure} ({formatCode(q.surgery.publicCode)})</>}
      </p>
      <p className="mt-3 whitespace-pre-line text-sm text-slate-700">{q.body}</p>

      {pending ? (
        <div className="mt-4 space-y-3">
          <p className={cn("flex items-center gap-1.5 text-xs", overdue ? "font-medium text-rose-700" : "text-slate-500")}>
            <Clock className="h-3.5 w-3.5" />
            {overdue ? "Plazo vencido el " : "Responder antes del "}
            {formatDateTime(q.dueAt)}
          </p>
          <textarea
            className={cn(FIELD_CLASSES, "min-h-[80px]")}
            placeholder="Escribí la respuesta para el paciente…"
            value={reply}
            maxLength={2000}
            onChange={(e) => setReply(e.target.value)}
          />
          <Button size="sm" disabled={busy || reply.trim().length === 0} onClick={() => void send()}>
            <MessageSquareReply className="mr-1.5 h-4 w-4" />
            Responder
          </Button>
        </div>
      ) : (
        <div className="mt-4 rounded-xl bg-emerald-50 p-3 text-sm text-slate-700">
          <p className="text-xs font-medium text-emerald-700">
            Respondida por {q.answeredBy?.fullName ?? "—"}
            {q.answeredAt && <> el {formatDateTime(q.answeredAt)}</>}
          </p>
          <p className="mt-1 whitespace-pre-line">{q.reply}</p>
        </div>
      )}
    </li>
  );
}

export default function Inquiries() {
  const { data: list = [], isLoading, error, refetch } = useQuery({
    queryKey: ["inquiries"],
    queryFn: () => api.get<Inquiry[]>("/api/inquiries"),
  });
  useRealtime(EVENTS, () => void refetch());
  const [filter, setFilter] = useState<Filter>("pendiente");

  const pendingList = list
    .filter((q) => q.status === "pendiente")
    .sort((a, b) => +new Date(a.dueAt) - +new Date(b.dueAt));
  const answered = list.filter((q) => q.status === "respondida");
  const options: FilterOption<Filter>[] = [
    { value: "pendiente", label: "Pendientes", count: pendingList.length },
    { value: "respondida", label: "Respondidas", count: answered.length },
    { value: "todas", label: "Todas", count: list.length },
  ];
  const visible = filter === "pendiente" ? pendingList : filter === "respondida" ? answered : [...pendingList, ...answered];

  return (
    <>
      <PageHeader
        title="Consultas de pacientes"
        description="Mensajes que los pacientes envían desde la app. Las urgentes se responden en 24 h y las normales en 48 h; al responder, al paciente le llega un email y una notificación."
      />
      {error && <ErrorAlert message={getErrorMessage(error)} />}
      <FilterPills options={options} value={filter} onChange={setFilter} className="mb-6" ariaLabel="Filtrar consultas" />
      <Card className="p-6">
        {isLoading ? (
          <Skeleton className="h-24 w-full" />
        ) : visible.length === 0 ? (
          <p className="text-sm text-slate-400">No hay consultas en este estado.</p>
        ) : (
          <ul className="space-y-3">
            {visible.map((q) => (
              <InquiryItem key={q.id} q={q} onAnswered={() => void refetch()} />
            ))}
          </ul>
        )}
      </Card>
    </>
  );
}
