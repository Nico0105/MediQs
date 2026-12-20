// ======================================================
// Mis controles (src/screens/PostopScreen.tsx)
// Historial cronológico de los controles postoperatorios
// que el equipo médico cargó sobre las cirugías del paciente:
// estado, evolución, medicación indicada y observaciones.
// Sólo lectura (los controles los carga el personal clínico).
// ======================================================
import { useCallback, useEffect, useState } from 'react';
import { RefreshControl, ScrollView, Text, View } from 'react-native';
import { api, getErrorMessage } from '../api';
import { base, colors, fmtDate, mono } from '../theme';
import { Badge, EmptyState, ErrorText, Icon, Loading, Notice, PageTitle } from '../components/ui';
import { POSTOP_STATUS_LABEL, type PostopRecord } from '../types';

const POSTOP_TONE: Record<string, { bg: string; fg: string }> = {
  estable: { bg: colors.secondaryContainer, fg: colors.onSecondaryContainer },
  mejorando: { bg: colors.primaryContainer, fg: colors.primary },
  con_complicaciones: { bg: colors.dangerContainer, fg: colors.danger },
  alta: { bg: colors.successContainer, fg: colors.success },
};

export default function PostopScreen() {
  const [records, setRecords] = useState<PostopRecord[] | null>(null);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      setRecords(await api.get<PostopRecord[]>('/api/me/postop'));
      setError(null);
    } catch (e) {
      setError(getErrorMessage(e));
    }
  }, []);

  useEffect(() => { void load(); }, [load]);

  const onRefresh = useCallback(async () => {
    setRefreshing(true);
    await load();
    setRefreshing(false);
  }, [load]);

  return (
    <ScrollView
      style={base.screen}
      contentContainerStyle={base.content}
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={colors.primary} />}
    >
      <PageTitle title="Mi seguimiento" subtitle="Controles e indicaciones de tu equipo médico." />
      <ErrorText message={error} />
      {!records && !error && <Loading />}
      {records?.length === 0 && (
        <EmptyState
          icon="clipboard-check-outline"
          title="Sin controles todavía"
          text="Después de tu cirugía, acá vas a ver cada control que cargue tu equipo médico."
        />
      )}

      {records?.map((item) => {
        const tone = POSTOP_TONE[item.status] ?? { bg: colors.surfaceLow, fg: colors.textMuted };
        return (
          <View key={item.id} style={[base.card, { gap: 8 }]}>
            <View style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' }}>
              <Badge label={POSTOP_STATUS_LABEL[item.status] ?? item.status} bg={tone.bg} fg={tone.fg} />
              <Text style={{ fontFamily: mono, color: colors.textMuted, fontSize: 13 }}>{fmtDate(item.createdAt)}</Text>
            </View>
            {item.surgery && <Text style={base.cardTitle}>{item.surgery.procedure}</Text>}
            {item.evolution && (
              <Text style={base.meta}>
                <Text style={{ fontWeight: '700', color: colors.text }}>Evolución: </Text>
                {item.evolution}
              </Text>
            )}
            {item.medication && (
              <View style={{ flexDirection: 'row', alignItems: 'center', gap: 8, backgroundColor: colors.surfaceLow, borderRadius: 12, padding: 12 }}>
                <Icon name="pill" size={20} color={colors.secondary} />
                <Text style={{ flex: 1, color: colors.text, fontSize: 15, fontWeight: '600' }}>Medicación: {item.medication}</Text>
              </View>
            )}
            {item.observations && <Text style={base.meta}>{item.observations}</Text>}
            {!item.compliance && (
              <Notice tone="warning" icon="alert-outline">Se registró que no se cumplieron las indicaciones.</Notice>
            )}
          </View>
        );
      })}
    </ScrollView>
  );
}
