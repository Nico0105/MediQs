// ======================================================
// Página de login (pages/Auth.tsx)
// Único punto de entrada al panel interno y al portal del
// paciente, con dos modos:
//   - Personal del hospital: email + contraseña. Las cuentas
//     las crea un administrador desde "Usuarios" (no hay
//     registro público).
//   - Paciente: email registrado en su ficha + DNI, igual que
//     en la app móvil. La cuenta se crea en el primer ingreso.
// Ambos con límite de 10 intentos cada 15 minutos.
// ======================================================
import { useState } from "react";
import { Navigate, useNavigate } from "react-router-dom";
import { Eye, EyeOff } from "lucide-react";
import { useAuth } from "../lib/auth-context";
import { getErrorMessage } from "../lib/api-client";
import { Button } from "../components/ui/button";
import { Input } from "../components/ui/input";
import { ErrorAlert } from "../components/ui/alert";
import { FilterPills } from "../components/ui/filter-pills";
import { BrandMark } from "../components/layout/BrandMark";
import { homePathFor } from "../components/RoleRoute";

export default function AuthPage() {
  const { user, login, patientLogin } = useAuth();
  const [mode, setMode] = useState<"staff" | "paciente">("staff");
  const [documentId, setDocumentId] = useState("");
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [err, setErr] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  // Si ya hay sesión, no tiene sentido mostrar el login.
  if (user) return <Navigate to={homePathFor(user.roles)} replace />;

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setErr(null);
    setLoading(true);
    try {
      if (mode === "paciente") await patientLogin(email, documentId);
      else await login(email, password);
      navigate("/");
    } catch (error) {
      setErr(getErrorMessage(error));
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="flex min-h-screen items-center justify-center px-6 py-16">
      <div className="w-full max-w-sm">
        <BrandMark size="lg" />
        <h1 className="mt-10 text-3xl font-semibold tracking-tight text-slate-900">Iniciar sesión</h1>
        <p className="mt-2 text-slate-500">Seguimiento de cirugías especializadas.</p>

        <FilterPills
          className="mt-8"
          ariaLabel="Tipo de acceso"
          value={mode}
          onChange={(m) => { setMode(m); setErr(null); }}
          options={[
            { value: "staff", label: "Personal del hospital" },
            { value: "paciente", label: "Soy paciente" },
          ]}
        />

        <form onSubmit={onSubmit} className="mt-8 space-y-6">
          <Input label="Email" type="email" value={email} onChange={setEmail} required />
          {mode === "paciente" ? (
            <div>
              <Input label="DNI" value={documentId} onChange={setDocumentId} required />
              <p className="mt-2 text-xs text-slate-400">Usá el email que dejaste en la clínica y tu DNI (con o sin puntos).</p>
            </div>
          ) : (
          <div className="relative">
            <Input
              label="Contraseña"
              type={showPassword ? "text" : "password"}
              value={password}
              onChange={setPassword}
              required
              minLength={8}
            />
            <button
              type="button"
              onClick={() => setShowPassword((s) => !s)}
              className="absolute right-2 top-[31px] rounded-lg p-1.5 text-slate-300 hover:text-slate-600"
              aria-label={showPassword ? "Ocultar contraseña" : "Mostrar contraseña"}
            >
              {showPassword ? <EyeOff className="h-4 w-4" /> : <Eye className="h-4 w-4" />}
            </button>
          </div>
          )}

          <ErrorAlert message={err} />

          <Button type="submit" size="lg" className="w-full" busy={loading}>
            Entrar
          </Button>
        </form>

        <p className="mt-10 text-sm text-slate-400">
          {mode === "staff" ? "¿Sin cuenta? Pedísela al administrador." : "¿Problemas para entrar? Consultá en recepción."}{" "}
          <a href="/board" className="text-slate-600 hover:text-slate-900">Sala de espera →</a>
        </p>
      </div>
    </main>
  );
}
