// ======================================================
// Tema visual de la app (src/theme.ts)
// Paleta clara del diseño "MediQs Mobile" (Stitch): azul de
// marca, verde azulado como acento y estados con fondo suave.
// Tipografías del sistema; los números (fechas, dolor, códigos)
// van en monoespaciada como en el diseño.
// ======================================================
import { Platform, StyleSheet } from 'react-native';

export const colors = {
  primary: '#1E3A8A',
  onPrimary: '#FFFFFF',
  primaryContainer: '#DCE1FF',
  onPrimaryContainer: '#00164E',
  secondary: '#0D9488',
  secondaryContainer: '#CCFBF1',
  onSecondaryContainer: '#003732',
  bg: '#F8F9FA',
  card: '#FFFFFF',
  surfaceLow: '#F1F5F9',
  border: '#E2E8F0',
  text: '#0F172A',
  textMuted: '#475569',
  textFaint: '#64748B',
  success: '#006C4A',
  successContainer: '#D1FAE5',
  warning: '#904D00',
  warningContainer: '#FEF3C7',
  danger: '#BF0715',
  dangerContainer: '#FEE2E2',
  purple: '#6D28D9',
  purpleContainer: '#EDE9FE',
};

export const mono = Platform.select({ ios: 'Menlo', android: 'monospace', default: 'monospace' });

type Tone = { label: string; bg: string; fg: string };

/** Etiqueta y colores de cada estado de cirugía (espejo del backend). */
export const STATUS_INFO: Record<string, Tone> = {
  programada: { label: 'Programada', bg: colors.primaryContainer, fg: colors.primary },
  en_quirofano: { label: 'En quirófano', bg: colors.warningContainer, fg: colors.warning },
  esperando_en_sala: { label: 'En recuperación', bg: colors.purpleContainer, fg: colors.purple },
  postoperatorio: { label: 'Postoperatorio', bg: colors.secondaryContainer, fg: colors.onSecondaryContainer },
  alta: { label: 'Alta', bg: colors.successContainer, fg: colors.success },
  cancelada: { label: 'Cancelada', bg: colors.dangerContainer, fg: colors.danger },
};

/** Estado visible con el número de sala: "En recuperación · Sala 2". */
export function statusInfo(status: string, waitingRoom?: string | null): Tone {
  const info = STATUS_INFO[status] ?? { label: status, bg: colors.surfaceLow, fg: colors.textMuted };
  if (status === 'esperando_en_sala' && waitingRoom) {
    return { ...info, label: `${info.label} · Sala ${waitingRoom.replace(/^sala\s*/i, '')}` };
  }
  return info;
}

/** Fecha corta "21/12/2026" y hora "14:50" en formato argentino. */
export function fmtDate(iso: string) {
  const d = new Date(iso);
  const p = (n: number) => String(n).padStart(2, '0');
  return `${p(d.getDate())}/${p(d.getMonth() + 1)}/${d.getFullYear()}`;
}
export function fmtTime(iso: string) {
  const d = new Date(iso);
  return `${String(d.getHours()).padStart(2, '0')}:${String(d.getMinutes()).padStart(2, '0')}`;
}
export const fmtDateTime = (iso: string) => `${fmtDate(iso)} · ${fmtTime(iso)}`;

/** Estilos base reutilizados por todas las pantallas. */
export const base = StyleSheet.create({
  screen: { flex: 1, backgroundColor: colors.bg },
  content: { padding: 16, paddingBottom: 32, gap: 16 },
  title: { color: colors.text, fontSize: 24, lineHeight: 30, fontWeight: '800', letterSpacing: -0.3 },
  subtitle: { color: colors.textMuted, fontSize: 15, lineHeight: 21, marginTop: 4 },
  sectionTitle: { color: colors.text, fontSize: 18, fontWeight: '700', marginTop: 8 },
  card: {
    backgroundColor: colors.card,
    borderRadius: 16,
    padding: 16,
    borderWidth: 1,
    borderColor: colors.border,
  },
  cardTitle: { color: colors.text, fontSize: 17, fontWeight: '700' },
  label: { color: colors.text, fontSize: 14, fontWeight: '600' },
  meta: { color: colors.textMuted, fontSize: 14, lineHeight: 20 },
  monoMeta: { color: colors.textMuted, fontSize: 14, fontFamily: mono },
  error: {
    color: colors.danger,
    backgroundColor: colors.dangerContainer,
    borderRadius: 12,
    padding: 12,
    fontSize: 14,
    overflow: 'hidden',
  },
  input: {
    backgroundColor: colors.card,
    color: colors.text,
    borderRadius: 12,
    borderWidth: 1,
    borderColor: colors.border,
    paddingHorizontal: 14,
    paddingVertical: 13,
    fontSize: 15,
  },
  button: {
    backgroundColor: colors.primary,
    borderRadius: 14,
    paddingVertical: 15,
    paddingHorizontal: 16,
    alignItems: 'center',
    justifyContent: 'center',
    flexDirection: 'row',
    gap: 8,
  },
  buttonText: { color: colors.onPrimary, fontSize: 15, fontWeight: '700' },
  buttonOutline: { backgroundColor: colors.card, borderWidth: 1, borderColor: colors.border },
  buttonOutlineText: { color: colors.text },
  chip: {
    borderRadius: 999,
    paddingHorizontal: 14,
    paddingVertical: 9,
    borderWidth: 1,
    borderColor: colors.border,
    backgroundColor: colors.surfaceLow,
  },
  chipActive: { backgroundColor: colors.primary, borderColor: colors.primary },
  chipText: { color: colors.textMuted, fontSize: 13, fontWeight: '600' },
  chipTextActive: { color: colors.onPrimary },
  divider: { height: 1, backgroundColor: colors.border },
});
