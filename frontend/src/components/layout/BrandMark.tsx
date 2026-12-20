// ======================================================
// BrandMark (components/layout/BrandMark.tsx)
// Logo oficial de MediQs: isotipo del estetoscopio + «MediQs»
// (la «Qs» en verde agua) y la bajada «SEGUIMIENTO DE CIRUGÍAS».
// Se repite en el encabezado, el login y la pantalla pública.
// `inverted` usa la versión clara para fondos oscuros (barra superior).
// ======================================================
import isotipo from "../../assets/isotipo.svg";
import isotipoClaro from "../../assets/isotipo-claro.svg";
import { cn } from "../../lib/cn";

export function BrandMark({
  subtitle,
  size = "md",
  inverted,
  hideNameOnMobile,
  className,
}: {
  /** Reemplaza la bajada del logo (por defecto sólo se muestra en tamaño grande). */
  subtitle?: string;
  size?: "md" | "lg";
  /** Versión clara para fondos oscuros. */
  inverted?: boolean;
  /** Muestra sólo el ícono en pantallas chicas (para hacer lugar a la navegación). */
  hideNameOnMobile?: boolean;
  className?: string;
}) {
  const lg = size === "lg";
  const bajada = subtitle ?? (lg ? "Seguimiento de cirugías" : undefined);
  return (
    <div className={cn("flex shrink-0 items-center", lg ? "gap-3" : "gap-2", className)}>
      <img src={inverted ? isotipoClaro : isotipo} alt="" aria-hidden className={lg ? "h-14 w-auto" : "h-9 w-auto"} />
      <span className={cn("leading-none", hideNameOnMobile && "hidden md:block")}>
        <span
          className={cn("block font-extrabold tracking-tight", inverted ? "text-white" : "text-slate-900", lg ? "text-[2rem]" : "text-xl")}
          style={{ fontFamily: "Montserrat, Inter, sans-serif" }}
        >
          Medi<span className={inverted ? "text-[#3FB0A3]" : "text-[#0E8A8F]"}>Qs</span>
        </span>
        {bajada && (
          <span
            className={cn("mt-1 block font-semibold uppercase", inverted ? "text-[#3FB0A3]" : "text-[#0E8A8F]", lg ? "text-[0.62rem] tracking-[0.32em]" : "text-[0.55rem] tracking-[0.25em]")}
            style={{ fontFamily: "Montserrat, Inter, sans-serif" }}
          >
            {bajada}
          </span>
        )}
      </span>
    </div>
  );
}
