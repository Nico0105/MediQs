// ======================================================
// Perfil del paciente (src/screens/ProfileScreen.tsx)
// Datos personales del paciente vinculado a la cuenta
// (sólo lectura: los administra el hospital) y botón de
// cierre de sesión (borra el JWT del dispositivo y da de
// baja el token de notificaciones push).
// ======================================================
import { Fragment, useCallback, useEffect, useState } from 'react';
import { ScrollView, Text, View } from 'react-native';
import { api, getErrorMessage, type SessionUser } from '../api';
import { base, colors, fmtDate, mono } from '../theme';
import { Badge, Button, ErrorText, Loading } from '../components/ui';
import type { OwnPatient } from '../types';

export default function ProfileScreen({ user, onSignOut }: { user: SessionUser; onSignOut: () => void }) {
  const [patient, setPatient] = useState<OwnPatient | null>(null);
  const [error, setError] = useState<string | null>(null);

  const load = useCallback(async () => {
    try {
      setPatient(await api.get<OwnPatient>('/api/me/patient'));
    } catch (e) {
      setError(getErrorMessage(e));
    }
  }, []);

  useEffect(() => { void load(); }, [load]);

  const name = patient ? `${patient.firstName} ${patient.lastName}` : '';
  const initials = patient ? `${patient.firstName[0] ?? ''}${patient.lastName[0] ?? ''}`.toUpperCase() : '';

  const rows: { label: string; value: string; monoText?: boolean; badge?: boolean; warning?: boolean }[] = patient
    ? [
        { label: 'Documento', value: patient.documentId, monoText: true },
        ...(patient.birthDate ? [{ label: 'Nacimiento', value: fmtDate(patient.birthDate), monoText: true }] : []),
        ...(patient.bloodType ? [{ label: 'Grupo sanguíneo', value: patient.bloodType, badge: true }] : []),
        ...(patient.phone ? [{ label: 'Teléfono', value: patient.phone, monoText: true }] : []),
        ...(patient.email ? [{ label: 'Email', value: patient.email }] : []),
        ...(patient.allergies ? [{ label: 'Alergias', value: patient.allergies, warning: true }] : []),
      ]
    : [];

  return (
    <ScrollView style={base.screen} contentContainerStyle={base.content}>
      <ErrorText message={error} />
      {!patient && !error && <Loading />}

      {patient && (
        <>
          <View style={{ flexDirection: 'row', alignItems: 'center', gap: 16 }}>
            <View style={{ width: 60, height: 60, borderRadius: 30, backgroundColor: colors.primaryContainer, alignItems: 'center', justifyContent: 'center' }}>
              <Text style={{ color: colors.onPrimaryContainer, fontSize: 20, fontWeight: '700' }}>{initials}</Text>
            </View>
            <View style={{ flex: 1 }}>
              <Text style={[base.title, { fontSize: 22 }]}>{name}</Text>
              <Text style={base.meta}>{user.email}</Text>
            </View>
          </View>

          <View style={[base.card, { paddingVertical: 4 }]}>
            {rows.map((r, i) => (
              <Fragment key={r.label}>
                {i > 0 && <View style={base.divider} />}
                <View style={{ flexDirection: 'row', justifyContent: 'space-between', alignItems: 'center', gap: 12, paddingVertical: 12 }}>
                  <Text style={[base.meta, { fontSize: 15 }]}>{r.label}</Text>
                  {r.badge ? (
                    <Badge label={r.value} bg={colors.dangerContainer} fg={colors.danger} monoText />
                  ) : (
                    <Text
                      style={{
                        color: r.warning ? colors.danger : colors.text,
                        fontWeight: r.warning ? '700' : '500',
                        fontSize: 14,
                        flexShrink: 1,
                        textAlign: 'right',
                        fontFamily: r.monoText ? mono : undefined,
                      }}
                    >
                      {r.value}
                    </Text>
                  )}
                </View>
              </Fragment>
            ))}
          </View>
        </>
      )}

      <Text style={base.meta}>Si algún dato es incorrecto, avisá en la administración del hospital.</Text>
      <Button label="Cerrar sesión" icon="logout" variant="danger" onPress={onSignOut} />
    </ScrollView>
  );
}
