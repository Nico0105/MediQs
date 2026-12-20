// ======================================================
// Pantalla de login (src/screens/LoginScreen.tsx)
// El paciente ingresa con el EMAIL que tiene cargado en el
// hospital y su número de DNI. En el primer ingreso el
// backend le crea la cuenta automáticamente. La sesión queda
// persistida en el dispositivo y se registra el push.
// ======================================================
import { useState } from 'react';
import { KeyboardAvoidingView, Platform, ScrollView, Text, TextInput, View } from 'react-native';
import { auth, getErrorMessage, type SessionUser } from '../api';
import { base, colors } from '../theme';
import { Button, ErrorText, Icon, Notice } from '../components/ui';

export default function LoginScreen({ onLogin }: { onLogin: (user: SessionUser) => void }) {
  const [email, setEmail] = useState('');
  const [dni, setDni] = useState('');
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function submit() {
    if (!email.trim() || !dni.trim()) {
      setError('Completá tu email y tu DNI.');
      return;
    }
    setError(null);
    setLoading(true);
    try {
      onLogin(await auth.login(email.trim(), dni.trim()));
    } catch (e) {
      setError(getErrorMessage(e));
    } finally {
      setLoading(false);
    }
  }

  return (
    <KeyboardAvoidingView style={base.screen} behavior={Platform.OS === 'ios' ? 'padding' : undefined}>
      <ScrollView contentContainerStyle={[base.content, { flexGrow: 1, justifyContent: 'center' }]} keyboardShouldPersistTaps="handled">
        <View style={{ alignItems: 'center', gap: 10, marginBottom: 8 }} accessibilityLabel="MediQs — Seguimiento de cirugías">
          <View style={{ width: 72, height: 72, borderRadius: 20, backgroundColor: colors.secondaryContainer, alignItems: 'center', justifyContent: 'center' }}>
            <Icon name="stethoscope" size={44} color={colors.secondary} />
          </View>
          <Text style={{ fontSize: 34, fontWeight: '800', color: colors.text, letterSpacing: -0.5 }}>
            Medi<Text style={{ color: colors.secondary }}>Qs</Text>
          </Text>
          <Text style={{ fontSize: 12, letterSpacing: 2.5, color: colors.secondary, fontWeight: '600' }}>SEGUIMIENTO DE CIRUGÍAS</Text>
        </View>

        <View style={[base.card, { gap: 14 }]}>
          <View>
            <Text style={base.cardTitle}>Ingresá a tu portal</Text>
            <Text style={[base.meta, { marginTop: 4 }]}>Usá el email que diste en el hospital y tu DNI.</Text>
          </View>

          <View style={{ gap: 8 }}>
            <Text style={base.label}>Email</Text>
            <TextInput
              style={base.input}
              placeholder="nombre@correo.com"
              placeholderTextColor={colors.textFaint}
              autoCapitalize="none"
              autoCorrect={false}
              keyboardType="email-address"
              textContentType="emailAddress"
              value={email}
              onChangeText={setEmail}
            />
          </View>
          <View style={{ gap: 8 }}>
            <Text style={base.label}>DNI</Text>
            <TextInput
              style={base.input}
              placeholder="Sin puntos"
              placeholderTextColor={colors.textFaint}
              keyboardType="number-pad"
              secureTextEntry
              maxLength={12}
              value={dni}
              onChangeText={setDni}
              onSubmitEditing={() => void submit()}
            />
          </View>

          <ErrorText message={error} />
          <Button label="Entrar" icon="login" onPress={() => void submit()} loading={loading} />
        </View>

        <Notice tone="info" icon="information-outline">
          ¿No podés ingresar? Verificá en recepción que tu email esté bien cargado.
        </Notice>
      </ScrollView>
    </KeyboardAvoidingView>
  );
}
