// ======================================================
// Mis cirugías (src/screens/SurgeriesScreen.tsx)
// Pantalla del PACIENTE autenticado: lista sus cirugías con
// estado actual. La próxima cirugía va primero, destacada y
// con su checklist preoperatorio abierto: mientras está
// programada, el paciente toca cada ítem para marcar "Lo hice"
// (marca propia); aparte se muestra si el hospital ya lo verificó.
// Consume /api/me/*, que garantiza que sólo ve su propia información.
// ======================================================
import { useCallback, useEffect, useMemo, useState } from 'react';
import { RefreshControl, ScrollView, Text, TouchableOpacity, View } from 'react-native';
import { api, getErrorMessage } from '../api';
import { base, colors, fmtDateTime, statusInfo } from '../theme';
import { Badge, EmptyState, ErrorText, Icon, InfoRow, Loading, PageTitle } from '../components/ui';
import type { ChecklistItem, OwnSurgery } from '../types';

/** Próxima cirugía: la programada más cercana (o la que está en curso hoy). */
function pickNext(list: OwnSurgery[]): OwnSurgery | null {
  const active = list.find((s) => ['en_quirofano', 'esperando_en_sala'].includes(s.status));
  if (active) return active;
  const upcoming = list
    .filter((s) => s.status === 'programada')
    .sort((a, b) => +new Date(a.scheduledAt) - +new Date(b.scheduledAt));
  return upcoming[0] ?? null;
}

export default function SurgeriesScreen({ onOpenMessages }: { onOpenMessages: () => void }) {
  const [surgeries, setSurgeries] = useState<OwnSurgery[] | null>(null);
  const [checklists, setChecklists] = useState<Record<string, ChecklistItem[]>>({});
  const [expanded, setExpanded] = useState<string | null>(null);
  const [refreshing, setRefreshing] = useState(false);
  const [savingId, setSavingId] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  const loadChecklist = useCallback(async (surgeryId: string) => {
    try {
      const items = await api.get<ChecklistItem[]>(`/api/me/surgeries/${surgeryId}/checklist`);
      setChecklists((prev) => ({ ...prev, [surgeryId]: items }));
    } catch (e) {
      setError(getErrorMessage(e));
    }
  }, []);

  const load = useCallback(async () => {
    try {
      const list = await api.get<OwnSurgery[]>('/api/me/surgeries');
      setSurgeries(list);
      setError(null);
      return list;
    } catch (e) {
      setError(getErrorMessage(e));
      return null;
    }
  }, []);

  // Al abrir: se despliega el checklist de la próxima cirugía.
  useEffect(() => {
    void load().then((list) => {
      const next = list && pickNext(list);
      if (next) {
        setExpanded(next.id);
        void loadChecklist(next.id);
      }
    });
  }, [load, loadChecklist]);

  const next = useMemo(() => (surgeries ? pickNext(surgeries) : null), [surgeries]);

  // Orden: la próxima primero; después las demás de la más reciente a la más antigua.
  const ordered = useMemo(() => {
    if (!surgeries) return [];
    const rest = surgeries
      .filter((s) => s.id !== next?.id)
      .sort((a, b) => +new Date(b.scheduledAt) - +new Date(a.scheduledAt));
    return next ? [next, ...rest] : rest;
  }, [surgeries, next]);

  function toggleChecklist(surgeryId: string) {
    if (expanded === surgeryId) return setExpanded(null);
    setExpanded(surgeryId);
    if (!checklists[surgeryId]) void loadChecklist(surgeryId);
  }

  /** Marca/desmarca "Lo hice" en un ítem y reemplaza la fila con la respuesta. */
  async function togglePatientMark(surgeryId: string, item: ChecklistItem) {
    if (savingId) return;
    setSavingId(item.id);
    setError(null);
    try {
      const updated = await api.patch<ChecklistItem>(`/api/me/checklist-items/${item.id}`, {
        checked: !item.patientChecked,
      });
      setChecklists((prev) => ({
        ...prev,
        [surgeryId]: prev[surgeryId].map((i) => (i.id === updated.id ? updated : i)),
      }));
    } catch (e) {
      setError(getErrorMessage(e));
    } finally {
      setSavingId(null);
    }
  }

  const onRefresh = useCallback(async () => {
    setRefreshing(true);
    await load();
    // Refresca también el checklist abierto (por si el hospital verificó algo).
    if (expanded) await loadChecklist(expanded);
    setRefreshing(false);
  }, [load, loadChecklist, expanded]);

  return (
    <ScrollView
      style={base.screen}
      contentContainerStyle={base.content}
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={colors.primary} />}
    >
      <PageTitle title="Mis cirugías" subtitle="Consultá tus intervenciones programadas y su checklist preoperatorio." />
      <ErrorText message={error} />
      {!surgeries && !error && <Loading />}
      {surgeries?.length === 0 && (
        <EmptyState icon="medical-bag" title="Sin cirugías" text="Todavía no tenés cirugías registradas en el hospital." />
      )}

      {ordered.map((s) => {
        const info = statusInfo(s.status, s.waitingRoom);
        const items = checklists[s.id];
        const isOpen = expanded === s.id;
        const isNext = s.id === next?.id;
        const editable = s.status === 'programada';
        const done = items?.filter((i) => i.patientChecked).length ?? 0;
        return (
          <View key={s.id} style={[base.card, isNext && { borderColor: colors.primary, borderWidth: 1.5 }]}>
            <View style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'flex-start', gap: 8 }}>
              <View style={{ flex: 1 }}>
                {isNext && (
                  <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6, marginBottom: 2 }}>
                    <View style={{ width: 8, height: 8, borderRadius: 4, backgroundColor: colors.secondary }} />
                    <Text style={{ color: colors.onSecondaryContainer, fontSize: 12, fontWeight: '600' }}>
                      {editable ? 'Próxima cirugía' : 'En curso'}
                    </Text>
                  </View>
                )}
                <Text style={base.cardTitle}>{s.procedure}</Text>
              </View>
              <Badge label={info.label} bg={info.bg} fg={info.fg} />
            </View>

            <View style={{ gap: 6, marginTop: 10 }}>
              <InfoRow icon="calendar-blank-outline" text={fmtDateTime(s.scheduledAt)} monoText />
              {s.operatingRoom && <InfoRow icon="door" text={`Quirófano ${s.operatingRoom.code}`} />}
              <InfoRow icon="ticket-confirmation-outline" text={`Código para tu familia: ${s.publicCode}`} />
            </View>

            <View style={[base.divider, { marginVertical: 12 }]} />

            <TouchableOpacity
              onPress={() => toggleChecklist(s.id)}
              style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' }}
            >
              <Text style={{ color: colors.primary, fontSize: 15, fontWeight: '700' }}>
                Ver checklist preoperatorio
              </Text>
              <Icon name={isOpen ? 'chevron-up' : 'chevron-down'} size={24} color={colors.primary} />
            </TouchableOpacity>

            {isOpen && (
              <View style={{ marginTop: 12, gap: 2 }}>
                {!items && <Loading />}
                {items && items.length === 0 && <Text style={base.meta}>Sin ítems de checklist para esta cirugía.</Text>}
                {items && items.length > 0 && (
                  <View style={{ marginBottom: 8, gap: 6 }}>
                    <Text style={base.meta}>
                      {editable ? 'Tocá cada ítem cuando lo cumplas' : 'Lo que marcaste antes de la cirugía'} ·{' '}
                      <Text style={{ fontWeight: '700', color: colors.text }}>{done} de {items.length}</Text>
                    </Text>
                    <View style={{ height: 6, borderRadius: 3, backgroundColor: colors.surfaceLow, overflow: 'hidden' }}>
                      <View
                        style={{
                          width: `${(done / items.length) * 100}%`,
                          height: '100%',
                          backgroundColor: done === items.length ? colors.success : colors.secondary,
                        }}
                      />
                    </View>
                  </View>
                )}
                {items?.map((item) => (
                  <TouchableOpacity
                    key={item.id}
                    disabled={!editable || savingId === item.id}
                    onPress={() => void togglePatientMark(s.id, item)}
                    style={{ flexDirection: 'row', alignItems: 'center', gap: 12, paddingVertical: 8, opacity: savingId === item.id ? 0.5 : 1 }}
                  >
                    <Icon
                      name={item.patientChecked ? 'checkbox-marked' : 'checkbox-blank-outline'}
                      size={26}
                      color={item.patientChecked ? colors.primary : colors.textFaint}
                    />
                    <View style={{ flex: 1 }}>
                      <Text style={{ color: colors.text, fontSize: 15 }}>{item.label}</Text>
                      <Text style={{ fontSize: 12, marginTop: 2, color: item.checked ? colors.success : colors.textFaint }}>
                        {item.checked
                          ? 'Verificado por el hospital'
                          : item.patientChecked
                            ? 'Falta que lo verifique el hospital'
                            : editable ? 'Tocá para marcarlo' : 'Sin marcar'}
                      </Text>
                    </View>
                    {item.checked && <Icon name="check-decagram" size={20} color={colors.success} />}
                  </TouchableOpacity>
                ))}
              </View>
            )}
          </View>
        );
      })}

      {surgeries && surgeries.length > 0 && (
        <TouchableOpacity onPress={onOpenMessages} style={{ flexDirection: 'row', justifyContent: 'center', gap: 6, paddingVertical: 4 }}>
          <Icon name="message-text-outline" size={18} color={colors.primary} />
          <Text style={{ color: colors.primary, fontWeight: '600', fontSize: 14 }}>¿Tenés dudas? Escribile a recepción</Text>
        </TouchableOpacity>
      )}
    </ScrollView>
  );
}
