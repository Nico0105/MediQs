// ======================================================
// Mensajes a recepción (src/screens/MessagesScreen.tsx)
// El paciente le escribe a la recepción del lugar y elige la
// urgencia, que define el plazo de respuesta:
//   Urgente → 24 h · Normal → 48 h
// Al enviar el mensaje se muestran las indicaciones pre y
// postoperatorias y los cuidados (GET /api/me/care-guide).
// Vistas: listado · nueva consulta · enviada · indicaciones.
// Las tres últimas ocupan toda la pantalla (con "volver").
// ======================================================
import { useCallback, useEffect, useState } from 'react';
import { RefreshControl, ScrollView, Text, TextInput, TouchableOpacity, View } from 'react-native';
import { api, getErrorMessage } from '../api';
import { base, colors, fmtDateTime } from '../theme';
import CareGuideView from '../components/CareGuideView';
import { BackHeader, Badge, Button, EmptyState, ErrorText, Icon, Loading, Notice, PageTitle } from '../components/ui';
import {
  RESPONSE_HOURS,
  type CareGuide,
  type Inquiry,
  type InquiryCreated,
  type InquiryUrgency,
  type OwnSurgery,
} from '../types';

type Mode = 'list' | 'compose' | 'sent' | 'guide';

const URGENCY_INFO: Record<InquiryUrgency, { label: string; hint: string; bg: string; fg: string }> = {
  urgente: { label: 'Urgente', hint: 'Respuesta en 24 h', bg: colors.dangerContainer, fg: colors.danger },
  normal: { label: 'Normal', hint: 'Respuesta en 48 h', bg: colors.primaryContainer, fg: colors.primary },
};

export default function MessagesScreen({ onFullScreen }: { onFullScreen: (full: boolean) => void }) {
  const [mode, setModeState] = useState<Mode>('list');
  const [inquiries, setInquiries] = useState<Inquiry[] | null>(null);
  const [surgeries, setSurgeries] = useState<OwnSurgery[]>([]);
  const [guide, setGuide] = useState<CareGuide | null>(null);
  const [sent, setSent] = useState<InquiryCreated | null>(null);
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState<string | null>(null);

  // Formulario
  const [subject, setSubject] = useState('');
  const [body, setBody] = useState('');
  const [urgency, setUrgency] = useState<InquiryUrgency>('normal');
  const [surgeryId, setSurgeryId] = useState<string | null>(null);
  const [sending, setSending] = useState(false);

  function setMode(next: Mode) {
    setModeState(next);
    onFullScreen(next !== 'list');
  }

  // Al salir de la pestaña, la barra inferior vuelve a mostrarse.
  useEffect(() => () => onFullScreen(false), [onFullScreen]);

  const load = useCallback(async () => {
    try {
      const [list, own] = await Promise.all([
        api.get<Inquiry[]>('/api/me/inquiries'),
        api.get<OwnSurgery[]>('/api/me/surgeries'),
      ]);
      setInquiries(list);
      setSurgeries(own.filter((s) => s.status !== 'cancelada'));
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

  function openCompose() {
    setSubject('');
    setBody('');
    setUrgency('normal');
    setSurgeryId(null);
    setError(null);
    setMode('compose');
  }

  async function openGuide() {
    setError(null);
    setMode('guide');
    if (!guide) {
      try {
        setGuide(await api.get<CareGuide>('/api/me/care-guide'));
      } catch (e) {
        setError(getErrorMessage(e));
      }
    }
  }

  async function send() {
    if (subject.trim().length < 3) return setError('Escribí un asunto (mínimo 3 caracteres).');
    if (body.trim().length < 5) return setError('Contanos tu consulta (mínimo 5 caracteres).');
    setSending(true);
    setError(null);
    try {
      const created = await api.post<InquiryCreated>('/api/me/inquiries', {
        subject: subject.trim(),
        body: body.trim(),
        urgency,
        surgeryId,
      });
      setSent(created);
      setGuide(created.careGuide);
      setInquiries((prev) => [created.inquiry, ...(prev ?? [])]);
      setMode('sent');
    } catch (e) {
      setError(getErrorMessage(e));
    } finally {
      setSending(false);
    }
  }

  // ---------------------------------------------------------------
  // Nueva consulta
  // ---------------------------------------------------------------
  if (mode === 'compose') {
    return (
      <View style={base.screen}>
        <BackHeader title="Nueva consulta" onBack={() => setMode('list')} />
        <ScrollView contentContainerStyle={base.content} keyboardShouldPersistTaps="handled">
          <Text style={base.meta}>La recepción te responde según la urgencia que elijas.</Text>

          <View style={{ gap: 8 }}>
            <Text style={base.label}>Urgencia</Text>
            <View style={{ flexDirection: 'row', gap: 10 }}>
              {(['urgente', 'normal'] as const).map((u) => {
                const info = URGENCY_INFO[u];
                const active = urgency === u;
                return (
                  <TouchableOpacity
                    key={u}
                    onPress={() => setUrgency(u)}
                    style={[
                      base.card,
                      { flex: 1 },
                      active && { borderColor: info.fg, borderWidth: 2, backgroundColor: info.bg },
                    ]}
                  >
                    <Text style={[base.cardTitle, active && { color: info.fg }]}>{info.label}</Text>
                    <Text style={[base.meta, { marginTop: 4 }]}>{info.hint}</Text>
                  </TouchableOpacity>
                );
              })}
            </View>
          </View>

          {surgeries.length > 0 && (
            <View style={{ gap: 8 }}>
              <Text style={base.label}>¿Sobre qué cirugía? (opcional)</Text>
              <View style={{ flexDirection: 'row', flexWrap: 'wrap', gap: 8 }}>
                {[{ id: null as string | null, procedure: 'General' }, ...surgeries].map((s) => {
                  const active = surgeryId === s.id;
                  return (
                    <TouchableOpacity key={s.id ?? 'none'} onPress={() => setSurgeryId(s.id)} style={[base.chip, active && base.chipActive]}>
                      <Text style={[base.chipText, active && base.chipTextActive]}>{s.procedure}</Text>
                    </TouchableOpacity>
                  );
                })}
              </View>
            </View>
          )}

          <View style={{ gap: 8 }}>
            <Text style={base.label}>Asunto</Text>
            <TextInput
              style={base.input}
              value={subject}
              onChangeText={setSubject}
              placeholder="Ej.: Duda sobre el ayuno"
              placeholderTextColor={colors.textFaint}
              maxLength={120}
            />
          </View>

          <View style={{ gap: 8 }}>
            <Text style={base.label}>Mensaje</Text>
            <TextInput
              style={[base.input, { minHeight: 110, textAlignVertical: 'top' }]}
              value={body}
              onChangeText={setBody}
              placeholder="Escribí tu consulta…"
              placeholderTextColor={colors.textFaint}
              multiline
              maxLength={2000}
            />
          </View>

          <Notice tone="warning" icon="alert-outline">
            Si tenés fiebre alta, sangrado o dolor intenso no esperes la respuesta: acudí a la guardia o llamá al{' '}
            <Text style={{ fontWeight: '700' }}>107</Text>.
          </Notice>

          <ErrorText message={error} />
          <Button label="Enviar a recepción" icon="send-outline" onPress={() => void send()} loading={sending} />
        </ScrollView>
      </View>
    );
  }

  // ---------------------------------------------------------------
  // Consulta enviada → confirmación + indicaciones
  // ---------------------------------------------------------------
  if (mode === 'sent' && sent) {
    return (
      <View style={base.screen}>
        <BackHeader title="Consulta enviada" onBack={() => setMode('list')} />
        <ScrollView contentContainerStyle={base.content}>
          <Notice tone="success" icon="email-check-outline">
            <Text style={{ fontWeight: '700' }}>Recibimos tu consulta. </Text>
            La recepción te va a responder dentro de las próximas {sent.responseHours} h (antes del{' '}
            {fmtDateTime(sent.inquiry.dueAt)}). Te avisamos por notificación y por email.
          </Notice>
          <Text style={base.sectionTitle}>Mientras tanto, tené en cuenta</Text>
          <CareGuideView guide={sent.careGuide} />
          <Button label="Volver a mis mensajes" onPress={() => setMode('list')} />
        </ScrollView>
      </View>
    );
  }

  // ---------------------------------------------------------------
  // Indicaciones y cuidados
  // ---------------------------------------------------------------
  if (mode === 'guide') {
    return (
      <View style={base.screen}>
        <BackHeader title="Indicaciones y cuidados" onBack={() => setMode('list')} />
        <ScrollView contentContainerStyle={base.content}>
          <ErrorText message={error} />
          {guide ? <CareGuideView guide={guide} /> : !error && <Loading />}
        </ScrollView>
      </View>
    );
  }

  // ---------------------------------------------------------------
  // Listado de consultas
  // ---------------------------------------------------------------
  return (
    <ScrollView
      style={base.screen}
      contentContainerStyle={base.content}
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={colors.primary} />}
    >
      <PageTitle
        title="Mensajes"
        subtitle={`Consultas a recepción · urgentes en ${RESPONSE_HOURS.urgente} h, normales en ${RESPONSE_HOURS.normal} h.`}
      />

      <View style={{ flexDirection: 'row', gap: 10 }}>
        <Button label="Nueva consulta" icon="email-outline" onPress={openCompose} style={{ flex: 1, paddingHorizontal: 8, gap: 6 }} />
        <Button label="Indicaciones" icon="clipboard-text-outline" variant="outline" onPress={() => void openGuide()} style={{ flex: 1, paddingHorizontal: 8, gap: 6 }} />
      </View>

      <ErrorText message={error} />
      {!inquiries && !error && <Loading />}
      {inquiries?.length === 0 && (
        <EmptyState
          icon="email-check-outline"
          title="Sin consultas enviadas"
          text="Todavía no enviaste consultas a recepción. Si tenés dudas sobre tu ayuno, medicación o turno, escribinos."
        />
      )}

      {inquiries?.map((q) => {
        const urg = URGENCY_INFO[q.urgency];
        const answered = q.status === 'respondida';
        const overdue = !answered && new Date(q.dueAt) < new Date();
        return (
          <View key={q.id} style={base.card}>
            <View style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'flex-start', gap: 8 }}>
              <Text style={[base.cardTitle, { flex: 1 }]}>{q.subject}</Text>
              <Badge label={urg.label} bg={urg.bg} fg={urg.fg} />
            </View>
            <Text style={[base.monoMeta, { fontSize: 12, marginTop: 4 }]}>{fmtDateTime(q.createdAt)}</Text>
            {q.surgery && <Text style={[base.meta, { fontSize: 13 }]}>Sobre: {q.surgery.procedure}</Text>}
            <Text style={{ color: colors.text, fontSize: 15, marginTop: 10, lineHeight: 21 }}>{q.body}</Text>

            {answered ? (
              <View style={{ marginTop: 12, padding: 12, borderRadius: 12, backgroundColor: colors.successContainer, gap: 4 }}>
                <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6 }}>
                  <Icon name="reply-outline" size={18} color={colors.success} />
                  <Text style={{ color: colors.success, fontSize: 13, fontWeight: '700' }}>
                    Respuesta de {q.answeredBy?.fullName ?? 'Recepción'}
                  </Text>
                </View>
                <Text style={{ color: colors.text, fontSize: 15, lineHeight: 21 }}>{q.reply}</Text>
              </View>
            ) : (
              <View style={{ flexDirection: 'row', alignItems: 'center', gap: 6, marginTop: 12 }}>
                <Icon name="clock-outline" size={18} color={overdue ? colors.warning : colors.textMuted} />
                <Text style={[base.meta, { flex: 1, color: overdue ? colors.warning : colors.textMuted }]}>
                  {overdue ? 'Plazo vencido: recepción te responde a la brevedad' : `Pendiente · respuesta antes del ${fmtDateTime(q.dueAt)}`}
                </Text>
              </View>
            )}
          </View>
        );
      })}
    </ScrollView>
  );
}
