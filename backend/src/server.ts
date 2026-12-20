// ======================================================
// Punto de entrada del backend (server.ts)
// Levanta el servidor HTTP con:
//   - Express (API REST bajo /api/*)
//   - Socket.io (eventos de tiempo real) sobre el mismo puerto
//   - helmet (headers de seguridad HTTP)
//   - CORS restringido a los orígenes configurados
//   - Manejador global de errores y apagado ordenado
// ======================================================
import "dotenv/config";
import express from "express";
import cors from "cors";
import helmet from "helmet";
import { createServer } from "http";
import { existsSync } from "fs";
import path from "path";
import { fileURLToPath } from "url";
import { Server as SocketServer } from "socket.io";

import { env } from "./config/env.js";
import { prisma } from "./lib/prisma.js";
import { setIo } from "./lib/realtime.js";
import { errorHandler } from "./middleware/error.js";
import authRoutes from "./routes/auth.js";
import userRoutes from "./routes/users.js";
import patientRoutes from "./routes/patients.js";
import surgeryRoutes from "./routes/surgeries.js";
import roomRoutes from "./routes/operating-rooms.js";
import appointmentRoutes from "./routes/appointments.js";
import publicRoutes from "./routes/public.js";
import checklistRoutes from "./routes/checklists.js";
import symptomRoutes from "./routes/symptoms.js";
import postopRoutes from "./routes/postop.js";
import historyRoutes from "./routes/history.js";
import meRoutes from "./routes/me.js";
import messageRoutes from "./routes/messages.js";
import inquiryRoutes from "./routes/inquiries.js";
import alertRoutes from "./routes/alerts.js";
import fcmTokenRoutes from "./routes/fcm-tokens.js";
import emailLogRoutes from "./routes/emails.js";
import { startReminderScheduler } from "./lib/scheduler.js";

const app = express();
const httpServer = createServer(app);

// Socket.io comparte el puerto HTTP; mismo control de orígenes que la API.
const io = new SocketServer(httpServer, {
  cors: { origin: env.corsOrigins },
});
setIo(io);

// --- Middlewares globales ---------------------------------------
// CSP ajustada para la web servida desde este mismo backend: fuentes de
// Google Fonts, WebSocket (Socket.IO) y APIs de Firebase para push web.
app.use(helmet({
  contentSecurityPolicy: {
    directives: {
      "default-src": ["'self'"],
      "script-src": ["'self'", "https://www.gstatic.com"],
      "style-src": ["'self'", "'unsafe-inline'", "https://fonts.googleapis.com"],
      "font-src": ["'self'", "https://fonts.gstatic.com", "data:"],
      "img-src": ["'self'", "data:", "blob:"],
      "connect-src": ["'self'", "wss:", "ws:", "https://*.googleapis.com", "https://www.gstatic.com"],
      "worker-src": ["'self'", "blob:"],
    },
  },
}));
// Render (y cualquier hosting con proxy) reenvía la IP real del usuario en
// X-Forwarded-For: se confía en un salto para que el límite de intentos de
// login sea por usuario y no compartido por todos.
app.set("trust proxy", 1);
app.use(cors({ origin: env.corsOrigins }));
app.use(express.json({ limit: "1mb" }));

// --- Rutas -------------------------------------------------------
/** Healthcheck para monitoreo/despliegue. */
app.get("/health", (_req, res) => res.json({ ok: true }));

app.use("/api/auth", authRoutes);
app.use("/api/users", userRoutes);
app.use("/api/patients", patientRoutes);
app.use("/api/surgeries", surgeryRoutes);
app.use("/api/operating-rooms", roomRoutes);
app.use("/api/appointments", appointmentRoutes);
app.use("/api/public", publicRoutes);
app.use("/api/alerts", alertRoutes);
// Módulo de cuidado del paciente (checklist, síntomas, seguimiento, historial).
// Estas rutas definen sus paths completos internamente (ej. /surgeries/:id/checklist).
app.use("/api", checklistRoutes);
app.use("/api", symptomRoutes);
app.use("/api", postopRoutes);
app.use("/api", historyRoutes);
app.use("/api", meRoutes);
app.use("/api", messageRoutes);
app.use("/api", inquiryRoutes);
// Notificaciones push y auditoría de emails.
app.use("/api/fcm-tokens", fcmTokenRoutes);
app.use("/api/email-logs", emailLogRoutes);

/** 404 explícito para rutas de API inexistentes. */
app.use("/api", (_req, res) => res.status(404).json({ error: "Ruta no encontrada" }));

// --- Frontend web (despliegue en un único servicio) --------------
// Si existe el build de la web (frontend/dist), el backend lo sirve
// en el mismo origen: así en Render hay un solo servicio y no hace
// falta CORS. Cualquier ruta que no sea de la API devuelve index.html
// (SPA con React Router).
const webDist = process.env.WEB_DIST
  ?? path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../frontend/dist");
if (existsSync(path.join(webDist, "index.html"))) {
  app.use(express.static(webDist, { index: false, maxAge: "1h" }));
  app.get("*", (_req, res) => res.sendFile(path.join(webDist, "index.html")));
  console.log(`[web] Sirviendo el frontend desde ${webDist}`);
}

// El manejador de errores SIEMPRE se registra al final.
app.use(errorHandler);

// --- Tiempo real -------------------------------------------------
io.on("connection", (socket) => {
  console.log("[socket] cliente conectado", socket.id);
  socket.on("disconnect", () => console.log("[socket] desconectado", socket.id));
});

// --- Arranque y apagado ordenado --------------------------------
httpServer.listen(env.port, () => {
  console.log(`MediQs backend escuchando en http://localhost:${env.port}`);
  // Recordatorios automáticos de cirugía (48 h / 24 h) por email + push.
  startReminderScheduler();
});

/** Cierra sockets, servidor HTTP y conexiones a la base antes de salir. */
async function shutdown(signal: string) {
  console.log(`[server] ${signal} recibido, cerrando…`);
  io.close();
  httpServer.close();
  await prisma.$disconnect();
  process.exit(0);
}
process.on("SIGINT", () => void shutdown("SIGINT"));
process.on("SIGTERM", () => void shutdown("SIGTERM"));
