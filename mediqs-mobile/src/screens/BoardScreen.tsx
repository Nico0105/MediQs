// ======================================================
// Sala de espera (src/screens/BoardScreen.tsx)
// Estado de las cirugías del día para FAMILIARES, sin login:
// consume /api/public/board (sólo códigos anónimos, nunca
// datos del paciente). Filtro por código, refresco cada 30 s
// y "tirar para refrescar".
// ======================================================
import { useCallback, useEffect, useMemo, useState } from 'react';
import { FlatList, RefreshControl, Text, TextInput, TouchableOpacity, View } from 'react-native';
import { api } from '../api';
import { base, colors, fmtTime, mono, statusInfo } from '../theme';
import { Badge, EmptyState, ErrorText, Icon, PageTitle } from '../components/ui';
import type { BoardItem } from '../types';

const REFRESH_INTERVAL_MS = 30_000;

export default function BoardScreen({ onPatientLogin }: { onPatientLogin: () => void }) {
  const [items, setItems] = useState<BoardItem[]>([]);
  const [query, setQuery] = useState('');
  const [refreshing, setRefreshing] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      setItems(await api.get<BoardItem[]>('/api/public/board'));
      setError(null);
    } catch {
      setError('No se pudo conectar con el servidor. Reintentando…');
    }
  }, []);

  // Carga inicial + refresco automático periódico.
  useEffect(() => {
    void load();
    const t = setInterval(() => void load(), REFRESH_INTERVAL_MS);
    return () => clearInterval(t);
  }, [load]);

  const onRefresh = useCallback(async () => {
    setRefreshing(true);
    await load();
    setRefreshing(false);
  }, [load]);

  // Filtro por el código público que el familiar tiene en mano.
  const visible = useMemo(() => {
    const q = query.trim().toUpperCase();
    return q ? items.filter((i) => i.publicCode.toUpperCase().includes(q)) : items;
  }, [items, query]);

  return (
    <FlatList
      style={base.screen}
      data={visible}
      keyExtractor={(item) => item.id}
      contentContainerStyle={base.content}
      keyboardShouldPersistTaps="handled"
      refreshControl={<RefreshControl refreshing={refreshing} onRefresh={onRefresh} tintColor={colors.primary} />}
      ListHeaderComponent={
        <View style={{ gap: 16 }}>
          <PageTitle title="Sala de espera" subtitle="Buscá el código que figura en el comprobante de ingreso." />
          <View style={[base.input, { flexDirection: 'row', alignItems: 'center', gap: 8, paddingVertical: 0 }]}>
            <Icon name="magnify" size={22} color={colors.textMuted} />
            <TextInput
              style={{ flex: 1, paddingVertical: 13, fontSize: 16, color: colors.text, fontFamily: mono }}
              placeholder="Ej.: FAC-01"
              placeholderTextColor={colors.textFaint}
              autoCapitalize="characters"
              value={query}
              onChangeText={setQuery}
            />
          </View>
          <ErrorText message={error} />
        </View>
      }
      ListEmptyComponent={
        <EmptyState
          icon="television"
          title={query ? 'Sin resultados' : 'Sin cirugías por ahora'}
          text={query ? 'No hay ninguna cirugía de hoy con ese código.' : 'Todavía no hay cirugías en curso para hoy.'}
        />
      }
      renderItem={({ item }) => {
        const info = statusInfo(item.status, item.waitingRoom);
        return (
          <View style={base.card}>
            <View style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center' }}>
              <Text style={{ color: colors.text, fontSize: 24, fontWeight: '700', fontFamily: mono }}>{item.publicCode}</Text>
              <Badge label={info.label} bg={info.bg} fg={info.fg} />
            </View>
            <View style={{ flexDirection: 'row', gap: 16, marginTop: 10 }}>
              <Text style={base.meta}>{item.operatingRoom?.name ?? 'Quirófano a confirmar'}</Text>
              <Text style={[base.meta, { fontFamily: mono }]}>{fmtTime(item.scheduledAt)} hs</Text>
            </View>
          </View>
        );
      }}
      ListFooterComponent={
        <View style={{ gap: 12, marginTop: 8 }}>
          <Text style={[base.meta, { fontSize: 12, textAlign: 'center' }]}>
            Por privacidad (Ley 25.326) sólo se muestra el código de seguimiento.
          </Text>
          <TouchableOpacity onPress={onPatientLogin} style={{ flexDirection: 'row', justifyContent: 'center', gap: 6 }}>
            <Icon name="account-outline" size={18} color={colors.primary} />
            <Text style={{ color: colors.primary, fontWeight: '700' }}>¿Sos el paciente? Ingresá a tu portal</Text>
          </TouchableOpacity>
        </View>
      }
    />
  );
}
