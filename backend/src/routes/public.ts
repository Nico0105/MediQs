// ======================================================
// Rutas públicas (/api/public)
// Endpoints SIN autenticación pensados para la pantalla
// de familiares en la sala de espera.
//
// Privacidad (Ley 25.326 y Ley 26.529): como el endpoint es
// público, el paciente se identifica ÚNICAMENTE por su código
// de seguimiento (ej. "CAT-01"), que se le entrega impreso al
// familiar en el ingreso. Nunca se envían nombre, apellido,
// documento ni procedimiento.
// ======================================================
import { Router } from "express";
import { prisma } from "../lib/prisma.js";

const router = Router();

/**
 * Etapas que se muestran en la sala de espera. Cuando el paciente pasa a
 * postoperatorio, recibe el alta o se cancela su cirugía, sale de la
 * pantalla para dejar lugar a los que siguen en el circuito.
 */
const BOARD_STATUSES = ["programada", "en_quirofano", "esperando_en_sala"] as const;

/**
 * Tablero del día: cirugías de hoy que siguen en el circuito, con su
 * estado en tiempo real. Devuelve sólo código de seguimiento, estado,
 * horarios, quirófano y sala de espera (datos operativos, no personales).
 */
router.get("/board", async (_req, res, next) => {
  try {
    // Rango [hoy 00:00, mañana 00:00) en hora local del servidor.
    const start = new Date();
    start.setHours(0, 0, 0, 0);
    const end = new Date(start);
    end.setDate(end.getDate() + 1);

    const list = await prisma.surgery.findMany({
      where: { scheduledAt: { gte: start, lt: end }, status: { in: [...BOARD_STATUSES] } },
      orderBy: { scheduledAt: "asc" },
      select: {
        id: true,
        publicCode: true,
        status: true,
        scheduledAt: true,
        startedAt: true,
        endedAt: true,
        // Sala de espera post-quirófano: dato operativo, no identifica al paciente.
        waitingRoom: true,
        operatingRoom: { select: { code: true, name: true } },
      },
    });

    res.json(list);
  } catch (e) { next(e); }
});

export default router;
