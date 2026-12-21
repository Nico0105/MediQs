// ======================================================
// Registro de síntomas (src/screens/SymptomsScreen.tsx)
// El paciente registra cómo se siente cada día: síntomas
// (dolor, fiebre, sangrado, etc.), nivel de dolor 0–10 y
// observaciones. Se guarda vía POST /api/me/symptoms y se
// muestra el historial de reportes anteriores.
// ======================================================
import { useCallback, useEffect, useState } from 'react';
import { RefreshControl, ScrollView, Text, TextInput, TouchableOpacity, View } from 'react-native';
import { api, getErrorMessage } from '../api';
import { base, colors, fmtDateTime, mono } from '../theme';
import { Badge, Button, ErrorText, Notice, PageTitle } from '../components/ui';
import { SYMPTOM_LABEL, SYMPTOM_OPTIONS, type SymptomAlert, type SymptomReport } from '../types';

/** Color de la insignia de dolor según la intensidad. */
function painTone(level: number) {
  if (level >= 8) return { bg: colors.dangerContainer, fg: colors.danger };
  if (level >= 4) return { bg: colors.warningContainer, fg: colors.warning };
  return { bg: colors.surfaceLow, fg: colors.textMuted };
}

export default function SymptomsScreen() {
  const [selected, setSelected] = useState<string[]>([]);
  const [painLevel, setPainLevel] = useState(0);
  const [notes, setNotes] = useState('');
  const [saving, setSaving] = useState(false);
  const [saved, setSaved] = useState(false);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [reports, setReports] = useState<SymptomReport[]>([]);

  const load = useCallback(async () => {
    try {
      setReports(await api.get<SymptomReport[]>('/api/me/symptoms'));
    } catch (e) {
      setError(getErrorMessage(e));
    }
  }, []);

  useEffect(() => { void load(); }, [load]);

  function toggle(value: string) {
    setSaved(false);
    setSelected((prev) => (prev.includes(value) ? prev.filter((s) => s !== value) : [...prev, value]));
  }

  async function submit() {
    setError(null);
    setSaved(false);
    setSaving(true);
    try {
      await api.post('/api/me/symptoms', { symptoms: selected, painLevel, notes: notes || null });
      setSelected([]);
      setPainLevel(0);
      setNotes('');
      setSaved(true);
      await load();
    } catch (e) {
      setError(getErrorMessage(e));
    } finally {
      setSaving(false);
    }
  }

  const onRefresh = useCallback(async () => {
    setRefreshing(true);
    await load();
    setRefreshing(false);
  }, [load]);

  const alarm = painLevel >= 8 || selected.includes('sangrado') || selected.includes('fiebre');

  return (
    <ScrollView
      style={base.screen}
      contentContainerStyle={base.content}
      keyboardShouldPersistTaps="handled"
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={colors.primary} />}
    >
      <PageTitle title="¿Cómo te sentís hoy?" subtitle="Marcá tus síntomas y tu nivel de dolor." />

      <View style={[base.card, { gap: 16 }]}>
        {/* Selección de síntomas */}
        <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8 }}>
          {SYMPTOM_OPTIONS.map((s) => {
            const active = selected.includes(s.value);
            return (
              <TouchableOpacity key={s.value} onPress={() => toggle(s.value)} style={[base.chip, active && base.chipActive]}>
                <Text style={[base.chipText, active && base.chipTextActive]}>{s.label}</Text>
              </TouchableOpacity>
            );
          })}
        </View>

        {/* Nivel de dolor 0-10 */}
        <View style={{ gap: 8 }}>
          <View style={{ flexDirection: 'row', justifyContent: 'space-between' }}>
            <Text style={base.label}>Nivel de dolor</Text>
            <Text style={{ fontFamily: mono, color: painLevel >= 8 ? colors.danger : colors.primary, fontWeight: '600' }}>
              {painLevel}/10
            </Text>
          </View>
          <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 6 }}>
            {Array.from({ length: 11 }, (_, n) => {
              const active = painLevel === n;
              const activeBg = n >= 8 ? colors.danger : colors.primary;
              return (
                <TouchableOpacity
                  key={n}
                  onPress={() => { setPainLevel(n); setSaved(false); }}
                  style={{
                    flexGrow: 1,
                    flexBasis: '14%',
                    height: 42,
                    borderRadius: 10,
                    alignItems: 'center',
                    justifyContent: 'center',
                    borderWidth: 1,
                    borderColor: active ? activeBg : colors.border,
                    backgroundColor: active ? activeBg : colors.surfaceLow,
                  }}
                >
                  <Text style={{ fontFamily: mono, fontSize: 15, color: active ? colors.onPrimary : colors.text }}>{n}</Text>
                </TouchableOpacity>
              );
            })}
          </View>
          <View style={{ flexDirection: 'row', justifyContent: 'space-between' }}>
            <Text style={[base.meta, { fontSize: 12 }]}>Sin dolor</Text>
            <Text style={[base.meta, { fontSize: 12 }]}>Muy intenso</Text>
          </View>
        </View>

        <View style={{ gap: 8 }}>
          <Text style={base.label}>Observaciones (opcional)</Text>
          <TextInput
            style={[base.input, { backgroundColor: colors.surfaceLow }]}
            placeholder="Ej.: Me arde al parpadear"
            placeholderTextColor={colors.textFaint}
            value={notes}
            onChangeText={setNotes}
            multiline
          />
        </View>

        {alarm ? (
          <Notice tone="warning" icon="alert-outline">
            Tu médico va a recibir una alerta. Si empeora, acudí a la guardia o llamá al 107.
          </Notice>
        ) : (
          <Notice tone="info" icon="stethoscope">
            Tu médico va a revisar tu reporte y te va a responder por la app y por mail.
          </Notice>
        )}
        <ErrorText message={error} />
        {saved && <Notice tone="success" icon="check-circle-outline">Síntomas registrados. ¡Gracias!</Notice>}

        <Button
          label={selected.length === 0 ? 'Elegí al menos un síntoma' : 'Registrar síntomas'}
          onPress={() => void submit()}
          loading={saving}
          disabled={selected.length === 0}
        />
      </View>

      {/* Historial de reportes */}
      <Text style={base.sectionTitle}>Mis reportes anteriores</Text>
      {reports.length === 0 && <Text style={base.meta}>Todavía no registraste síntomas.</Text>}
      {reports.map((r) => {
        const tone = painTone(r.painLevel);
        return (
          <View key={r.id} style={base.card}>
            <View style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'flex-start', gap: 8 }}>
              <Text style={[base.cardTitle, { flex: 1 }]}>{r.symptoms.map((s) => SYMPTOM_LABEL[s] ?? s).join(', ')}</Text>
              <Badge label={`Dolor ${r.painLevel}/10`} bg={tone.bg} fg={tone.fg} monoText />
            </View>
            {r.notes && <Text style={[base.meta, { marginTop: 6 }]}>{r.notes}</Text>}
            <Text style={[base.monoMeta, { fontSize: 12, marginTop: 6 }]}>{fmtDateTime(r.reportedAt)}</Text>
            <DoctorReply alerts={r.alerts ?? []} />
          </View>
        );
      })}
    </ScrollView>
  );
}

/** Respuesta del médico a las alertas que generó un reporte. */
function DoctorReply({ alerts }: { alerts: SymptomAlert[] }) {
  if (alerts.length === 0) return null;
  const reviewed = alerts.filter((a) => a.status !== 'pendiente');
  if (reviewed.length === 0) {
    return (
      <View style={{ marginTop: 10 }}>
        <Notice tone="warning" icon="clock-outline">Tu médico todavía está revisando este reporte.</Notice>
      </View>
    );
  }
  return (
    <View style={{ marginTop: 10, gap: 8 }}>
      {reviewed.map((a) => (
        <Notice key={a.id} tone={a.status === 'confirmada' ? 'danger' : 'info'} icon="stethoscope">
          <Text style={{ fontWeight: '700' }}>
            {a.reviewedBy?.fullName ?? 'Tu médico'}
            {a.status === 'confirmada' ? ' · Requiere seguimiento' : ' · Revisado, sin intervención'}
            {'\n'}
          </Text>
          {a.reviewNote}
          {a.reviewedAt ? <Text style={{ color: colors.textMuted, fontSize: 12 }}>{'\n'}{fmtDateTime(a.reviewedAt)}</Text> : null}
        </Notice>
      ))}
    </View>
  );
}
