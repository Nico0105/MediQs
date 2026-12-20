// ======================================================
// Componentes visuales compartidos (src/components/ui.tsx)
// Encabezado con la marca, encabezado con "volver", insignias,
// botones, avisos y estados vacíos del diseño MediQs Mobile.
// ======================================================
import type { ComponentProps, ReactNode } from 'react';
import { ActivityIndicator, Text, TouchableOpacity, View, type ViewStyle } from 'react-native';
import { MaterialCommunityIcons } from '@expo/vector-icons';
import { base, colors, mono } from '../theme';

export type IconName = ComponentProps<typeof MaterialCommunityIcons>['name'];

export function Icon({ name, size = 22, color = colors.text }: { name: IconName; size?: number; color?: string }) {
  return <MaterialCommunityIcons name={name} size={size} color={color} />;
}

/** Encabezado superior: isotipo + "MediQs" + etiqueta a la derecha. */
export function AppHeader({ tag }: { tag: string }) {
  return (
    <View
      style={{
        flexDirection: 'row',
        alignItems: 'center',
        justifyContent: 'space-between',
        paddingHorizontal: 16,
        paddingVertical: 12,
        backgroundColor: colors.card,
        borderBottomWidth: 1,
        borderBottomColor: colors.border,
      }}
    >
      <View style={{ flexDirection: 'row', alignItems: 'center', gap: 10 }}>
        <View
          style={{
            width: 34, height: 34, borderRadius: 10, backgroundColor: colors.secondaryContainer,
            alignItems: 'center', justifyContent: 'center',
          }}
        >
          <Icon name="stethoscope" size={22} color={colors.secondary} />
        </View>
        <Text style={{ fontSize: 20, fontWeight: '800', color: colors.text, letterSpacing: -0.3 }}>
          Medi<Text style={{ color: colors.secondary }}>Qs</Text>
        </Text>
      </View>
      <View style={{ backgroundColor: colors.surfaceLow, borderRadius: 999, paddingHorizontal: 10, paddingVertical: 4 }}>
        <Text style={{ color: colors.textMuted, fontSize: 12, fontWeight: '500' }}>{tag}</Text>
      </View>
    </View>
  );
}

/** Encabezado de una pantalla secundaria con botón para volver. */
export function BackHeader({ title, onBack }: { title: string; onBack: () => void }) {
  return (
    <View
      style={{
        flexDirection: 'row', alignItems: 'center', gap: 12, paddingHorizontal: 16, paddingVertical: 10,
        backgroundColor: colors.card, borderBottomWidth: 1, borderBottomColor: colors.border,
      }}
    >
      <TouchableOpacity
        onPress={onBack}
        accessibilityLabel="Volver"
        style={{
          width: 40, height: 40, borderRadius: 12, borderWidth: 1, borderColor: colors.border,
          alignItems: 'center', justifyContent: 'center', backgroundColor: colors.surfaceLow,
        }}
      >
        <Icon name="arrow-left" size={22} />
      </TouchableOpacity>
      <Text style={{ fontSize: 19, fontWeight: '700', color: colors.text }}>{title}</Text>
    </View>
  );
}

/** Título + subtítulo de cada pantalla. */
export function PageTitle({ title, subtitle }: { title: string; subtitle?: string }) {
  return (
    <View>
      <Text style={base.title}>{title}</Text>
      {subtitle ? <Text style={base.subtitle}>{subtitle}</Text> : null}
    </View>
  );
}

/** Insignia de estado (fondo suave + texto del mismo tono). */
export function Badge({ label, bg, fg, monoText }: { label: string; bg: string; fg: string; monoText?: boolean }) {
  return (
    <View style={{ backgroundColor: bg, borderRadius: 999, paddingHorizontal: 10, paddingVertical: 4, alignSelf: 'flex-start' }}>
      <Text style={{ color: fg, fontSize: 12, fontWeight: '700', fontFamily: monoText ? mono : undefined }}>{label}</Text>
    </View>
  );
}

/** Fila con ícono + texto (fecha, quirófano, etc.). */
export function InfoRow({ icon, text, monoText }: { icon: IconName; text: string; monoText?: boolean }) {
  return (
    <View style={{ flexDirection: 'row', alignItems: 'center', gap: 8 }}>
      <Icon name={icon} size={20} color={colors.textMuted} />
      <Text style={[base.meta, monoText && { fontFamily: mono }]}>{text}</Text>
    </View>
  );
}

export function Button({
  label, icon, onPress, loading, disabled, variant = 'primary', style,
}: {
  label: string;
  icon?: IconName;
  onPress: () => void;
  loading?: boolean;
  disabled?: boolean;
  variant?: 'primary' | 'outline' | 'danger';
  style?: ViewStyle;
}) {
  const outline = variant === 'outline';
  const fg = outline ? colors.text : colors.onPrimary;
  return (
    <TouchableOpacity
      onPress={onPress}
      disabled={disabled || loading}
      style={[
        base.button,
        outline && base.buttonOutline,
        variant === 'danger' && { backgroundColor: colors.danger },
        (disabled || loading) && { opacity: 0.5 },
        style,
      ]}
    >
      {loading ? (
        <ActivityIndicator color={fg} />
      ) : (
        <>
          {icon && <Icon name={icon} size={20} color={outline ? colors.secondary : fg} />}
          <Text numberOfLines={1} style={[base.buttonText, outline && base.buttonOutlineText]}>{label}</Text>
        </>
      )}
    </TouchableOpacity>
  );
}

/** Aviso destacado (advertencia, éxito o información). */
export function Notice({ tone, icon, children }: { tone: 'warning' | 'success' | 'info' | 'danger'; icon: IconName; children: ReactNode }) {
  const palette = {
    warning: { bg: colors.warningContainer, fg: colors.warning },
    success: { bg: colors.successContainer, fg: colors.success },
    info: { bg: colors.primaryContainer, fg: colors.primary },
    danger: { bg: colors.dangerContainer, fg: colors.danger },
  }[tone];
  return (
    <View style={{ flexDirection: 'row', gap: 10, backgroundColor: palette.bg, borderRadius: 16, padding: 14 }}>
      <Icon name={icon} size={22} color={palette.fg} />
      <Text style={{ flex: 1, color: colors.text, fontSize: 14, lineHeight: 20 }}>{children}</Text>
    </View>
  );
}

/** Tarjeta de estado vacío con ícono, título y texto. */
export function EmptyState({ icon, title, text }: { icon: IconName; title: string; text: string }) {
  return (
    <View style={[base.card, { alignItems: 'center', paddingVertical: 28, gap: 8 }]}>
      <View
        style={{
          width: 48, height: 48, borderRadius: 24, backgroundColor: colors.surfaceLow,
          alignItems: 'center', justifyContent: 'center', marginBottom: 4,
        }}
      >
        <Icon name={icon} size={24} color={colors.textMuted} />
      </View>
      <Text style={[base.cardTitle, { textAlign: 'center' }]}>{title}</Text>
      <Text style={[base.meta, { textAlign: 'center' }]}>{text}</Text>
    </View>
  );
}

export function ErrorText({ message }: { message: string | null }) {
  return message ? <Text style={base.error}>{message}</Text> : null;
}

export function Loading() {
  return <ActivityIndicator color={colors.primary} style={{ marginTop: 24 }} />;
}
