// ======================================================
// MediQs Mobile — App principal (App.tsx)
// Orquesta la sesión y la navegación de la app:
//   - Sin login: tablero público para familiares + acceso
//     al login del paciente.
//   - Con login (rol paciente): pestañas Cirugías (con
//     checklist), Mensajes (consultas a recepción +
//     indicaciones y cuidados), Síntomas, Controles y Perfil.
// La sesión JWT se restaura y RENUEVA al abrir la app
// (expo-secure-store + POST /api/auth/refresh) y al
// iniciar sesión se registra el token de push (FCM).
// ======================================================
import { useEffect, useState } from 'react';
import { StatusBar } from 'expo-status-bar';
import { ActivityIndicator, Text, TouchableOpacity, View } from 'react-native';
import { SafeAreaProvider, SafeAreaView } from 'react-native-safe-area-context';
import { auth, type SessionUser } from './src/api';
import { registerMobilePush, unregisterMobilePush } from './src/push';
import { base, colors } from './src/theme';
import { AppHeader, Icon, type IconName } from './src/components/ui';
import LoginScreen from './src/screens/LoginScreen';
import BoardScreen from './src/screens/BoardScreen';
import SurgeriesScreen from './src/screens/SurgeriesScreen';
import SymptomsScreen from './src/screens/SymptomsScreen';
import PostopScreen from './src/screens/PostopScreen';
import ProfileScreen from './src/screens/ProfileScreen';
import MessagesScreen from './src/screens/MessagesScreen';

/** Pestañas disponibles según haya sesión o no. */
type Tab = 'board' | 'login' | 'surgeries' | 'messages' | 'symptoms' | 'postop' | 'profile';

type TabDef = { key: Tab; label: string; icon: IconName; iconActive: IconName };

const GUEST_TABS: TabDef[] = [
  { key: 'board', label: 'Sala de espera', icon: 'television', iconActive: 'television' },
  { key: 'login', label: 'Soy paciente', icon: 'account-outline', iconActive: 'account' },
];

const PATIENT_TABS: TabDef[] = [
  { key: 'surgeries', label: 'Cirugías', icon: 'medical-bag', iconActive: 'medical-bag' },
  { key: 'messages', label: 'Mensajes', icon: 'message-text-outline', iconActive: 'message-text' },
  { key: 'symptoms', label: 'Síntomas', icon: 'heart-outline', iconActive: 'heart' },
  { key: 'postop', label: 'Controles', icon: 'clipboard-check-outline', iconActive: 'clipboard-check' },
  { key: 'profile', label: 'Perfil', icon: 'account-outline', iconActive: 'account' },
];

export default function App() {
  const [user, setUser] = useState<SessionUser | null>(null);
  const [booting, setBooting] = useState(true);
  const [tab, setTab] = useState<Tab>('board');
  // Pantallas secundarias (nueva consulta, indicaciones) ocupan toda la pantalla.
  const [fullScreen, setFullScreen] = useState(false);

  // Restauración (y renovación) de la sesión persistida al abrir la app.
  useEffect(() => {
    auth
      .restore()
      .then((restored) => {
        setUser(restored);
        if (restored) {
          setTab('surgeries');
          void registerMobilePush();
        }
      })
      .finally(() => setBooting(false));
  }, []);

  /** Login exitoso: registra push y entra al portal del paciente. */
  function handleLogin(logged: SessionUser) {
    setUser(logged);
    setTab('surgeries');
    void registerMobilePush();
  }

  /** Logout: da de baja el push y borra la sesión del dispositivo. */
  async function handleSignOut() {
    await unregisterMobilePush();
    await auth.signOut();
    setUser(null);
    setTab('board');
  }

  function goTo(next: Tab) {
    setFullScreen(false);
    setTab(next);
  }

  const tabs = user ? PATIENT_TABS : GUEST_TABS;

  return (
    <SafeAreaProvider>
      <SafeAreaView style={[base.screen, { backgroundColor: colors.card }]} edges={['top', 'bottom']}>
        <StatusBar style="dark" />

        {booting ? (
          <View style={[base.screen, { justifyContent: 'center', alignItems: 'center' }]}>
            <ActivityIndicator color={colors.primary} size="large" />
          </View>
        ) : (
          <>
            {!fullScreen && <AppHeader tag={user ? 'Portal Paciente' : 'Familiares'} />}

            {/* Contenido de la pestaña activa */}
            <View style={base.screen}>
              {tab === 'board' && <BoardScreen onPatientLogin={() => goTo('login')} />}
              {tab === 'login' && <LoginScreen onLogin={handleLogin} />}
              {tab === 'surgeries' && user && <SurgeriesScreen onOpenMessages={() => goTo('messages')} />}
              {tab === 'messages' && user && <MessagesScreen onFullScreen={setFullScreen} />}
              {tab === 'symptoms' && user && <SymptomsScreen />}
              {tab === 'postop' && user && <PostopScreen />}
              {tab === 'profile' && user && (
                <ProfileScreen user={user} onSignOut={() => void handleSignOut()} />
              )}
            </View>

            {/* Barra de pestañas */}
            {!fullScreen && (
              <View
                style={{
                  flexDirection: 'row',
                  borderTopWidth: 1,
                  borderTopColor: colors.border,
                  backgroundColor: colors.card,
                  paddingTop: 8,
                  paddingBottom: 6,
                }}
              >
                {tabs.map((t) => {
                  const active = tab === t.key;
                  return (
                    <TouchableOpacity
                      key={t.key}
                      onPress={() => goTo(t.key)}
                      accessibilityRole="tab"
                      accessibilityState={{ selected: active }}
                      style={{ flex: 1, alignItems: 'center', gap: 4 }}
                    >
                      <View
                        style={{
                          paddingHorizontal: 16,
                          paddingVertical: 4,
                          borderRadius: 999,
                          backgroundColor: active ? colors.primaryContainer : 'transparent',
                        }}
                      >
                        <Icon
                          name={active ? t.iconActive : t.icon}
                          size={22}
                          color={active ? colors.primary : colors.textMuted}
                        />
                      </View>
                      <Text
                        style={{
                          fontSize: 12,
                          fontWeight: active ? '700' : '500',
                          color: active ? colors.primary : colors.textMuted,
                        }}
                      >
                        {t.label}
                      </Text>
                    </TouchableOpacity>
                  );
                })}
              </View>
            )}
          </>
        )}
      </SafeAreaView>
    </SafeAreaProvider>
  );
}
