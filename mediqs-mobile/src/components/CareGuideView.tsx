// ======================================================
// Guía de cuidados (src/components/CareGuideView.tsx)
// Muestra las indicaciones preoperatorias, postoperatorias,
// los cuidados en casa y los signos de alarma. Arriba van
// los datos PERSONALIZADOS del paciente: su próxima cirugía
// y la última medicación/observación de su equipo médico.
// ======================================================
import { Text, View } from 'react-native';
import { base, colors, fmtDate, fmtDateTime, mono } from '../theme';
import { Icon, Notice, type IconName } from './ui';
import type { CareGuide } from '../types';

function Section({ icon, title, items, bg, fg, bullet = 'check-circle-outline' }: {
  icon: IconName;
  title: string;
  items: string[];
  bg: string;
  fg: string;
  bullet?: IconName;
}) {
  if (items.length === 0) return null;
  return (
    <View style={base.card}>
      <View style={{ flexDirection: 'row', alignItems: 'center', gap: 10 }}>
        <View style={{ width: 34, height: 34, borderRadius: 10, backgroundColor: bg, alignItems: 'center', justifyContent: 'center' }}>
          <Icon name={icon} size={20} color={fg} />
        </View>
        <Text style={base.cardTitle}>{title}</Text>
      </View>
      <View style={{ marginTop: 12, gap: 10 }}>
        {items.map((item) => (
          <View key={item} style={{ flexDirection: 'row', gap: 10 }}>
            <Icon name={bullet} size={20} color={fg} />
            <Text style={{ color: colors.textMuted, fontSize: 15, flex: 1, lineHeight: 21 }}>{item}</Text>
          </View>
        ))}
      </View>
    </View>
  );
}

export default function CareGuideView({ guide }: { guide: CareGuide }) {
  const { nextSurgery, latestIndications } = guide;

  return (
    <View style={{ gap: 16 }}>
      {/* Datos personalizados */}
      {nextSurgery && (
        <View style={[base.card, { borderColor: colors.primary, borderWidth: 1.5, flexDirection: 'row', alignItems: 'center' }]}>
          <View style={{ flex: 1 }}>
            <Text style={{ color: colors.primary, fontSize: 12, fontWeight: '600' }}>Tu próxima cirugía</Text>
            <Text style={[base.cardTitle, { marginTop: 2 }]}>{nextSurgery.procedure}</Text>
            <Text style={[base.monoMeta, { marginTop: 4 }]}>{fmtDateTime(nextSurgery.scheduledAt)} hs</Text>
            {nextSurgery.surgeonName && <Text style={[base.meta, { marginTop: 2 }]}>{nextSurgery.surgeonName}</Text>}
          </View>
          <View style={{ width: 44, height: 44, borderRadius: 22, backgroundColor: colors.primaryContainer, alignItems: 'center', justifyContent: 'center' }}>
            <Icon name="calendar-clock" size={22} color={colors.primary} />
          </View>
        </View>
      )}

      {latestIndications && (latestIndications.medication || latestIndications.observations) && (
        <View style={base.card}>
          <View style={{ flexDirection: 'row', justifyContent: 'space-between' }}>
            <Text style={{ color: colors.onSecondaryContainer, fontSize: 12, fontWeight: '600' }}>Indicaciones de tu médico</Text>
            <Text style={{ color: colors.textMuted, fontSize: 12, fontFamily: mono }}>{fmtDate(latestIndications.createdAt)}</Text>
          </View>
          <Text style={[base.cardTitle, { marginTop: 4 }]}>{latestIndications.surgery.procedure}</Text>
          {latestIndications.medication && (
            <View style={{ flexDirection: 'row', alignItems: 'center', gap: 8, marginTop: 10, backgroundColor: colors.secondaryContainer, borderRadius: 12, padding: 12 }}>
              <Icon name="pill" size={20} color={colors.secondary} />
              <Text style={{ flex: 1, color: colors.onSecondaryContainer, fontSize: 15, fontWeight: '600' }}>
                Medicación: {latestIndications.medication}
              </Text>
            </View>
          )}
          {latestIndications.observations && (
            <Text style={[base.meta, { marginTop: 8 }]}>{latestIndications.observations}</Text>
          )}
        </View>
      )}

      <Section icon="hospital-box-outline" title="Antes de la cirugía" items={guide.preop} bg={colors.primaryContainer} fg={colors.primary} />
      <Section icon="bandage" title="Después de la cirugía" items={guide.postop} bg={colors.secondaryContainer} fg={colors.secondary} />
      <Section icon="home-heart" title="Cuidados en casa" items={guide.homeCare} bg={colors.successContainer} fg={colors.success} />
      <Section icon="alert-outline" title="Signos de alarma" items={guide.warningSigns} bg={colors.dangerContainer} fg={colors.danger} bullet="alert-circle-outline" />

      <Notice tone="danger" icon="phone">{guide.emergencyNote}</Notice>
    </View>
  );
}
