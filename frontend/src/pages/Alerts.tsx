// ======================================================
// Alertas clínicas (pages/Alerts.tsx)
// Bandeja de alertas de posibles complicaciones
// postoperatorias, generadas automáticamente a partir de los
// síntomas que reporta el paciente: todo reporte llega acá
// (con signos de alarma: dolor >= 8/10, fiebre,
// sangrado) o de un control "con complicaciones".
// Quién valida: el MÉDICO. Confirma (requiere intervención) o
// descarta cada alerta con una observación; queda registrado
// quién y cuándo. El resto del personal clínico sólo la ve.
// ======================================================
import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { api, getErrorMessage } from "../lib/api-client";
import { useRealtime } from "../hooks/use-realtime";
import { Card } from "../components/ui/card";
import { ErrorAlert } from "../components/ui/alert";
import { FilterPills, type FilterOption } from "../components/ui/filter-pills";
import { PageHeader } from "../components/ui/page-header";
import { Skeleton } from "../components/ui/skeleton";
import AlertList from "../components/AlertList";
import type { AlertStatus, ClinicalAlert } from "../lib/types";

type Filter = "todas" | AlertStatus;
const ALERT_EVENTS = ["alert:new", "alert:reviewed"] as const;

export default function Alerts() {
  const { data: alerts = [], isLoading, error, refetch } = useQuery({
    queryKey: ["alerts"],
    queryFn: () => api.get<ClinicalAlert[]>("/api/alerts"),
  });
  useRealtime(ALERT_EVENTS, () => void refetch());
  const [filter, setFilter] = useState<Filter>("pendiente");

  const count = (s: AlertStatus) => alerts.filter((a) => a.status === s).length;
  const options: FilterOption<Filter>[] = [
    { value: "pendiente", label: "Pendientes", count: count("pendiente") },
    { value: "confirmada", label: "Confirmadas", count: count("confirmada") },
    { value: "descartada", label: "Descartadas", count: count("descartada") },
    { value: "todas", label: "Todas", count: alerts.length },
  ];
  const visible = filter === "todas" ? alerts : alerts.filter((a) => a.status === filter);

  return (
    <>
      <PageHeader
        title="Alertas clínicas"
        description="Cada reporte de síntomas de los pacientes y las posibles complicaciones postoperatorias. Las valida el médico: las confirma o las descarta con una observación, y al paciente le llega su respuesta por mail y en la app."
      />
      {error && <ErrorAlert message={getErrorMessage(error)} />}
      <FilterPills options={options} value={filter} onChange={setFilter} className="mb-6" ariaLabel="Filtrar alertas" />
      <Card className="p-6">
        {isLoading ? (
          <Skeleton className="h-24 w-full" />
        ) : (
          <AlertList alerts={visible} showPatient onReviewed={() => void refetch()} emptyText="No hay alertas en este estado." />
        )}
      </Card>
    </>
  );
}
