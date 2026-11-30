// Shared mock data, frames, viewer and swatches for the four Taller 3D proposals (2026-11-17).
// Everything here is MOCK: one classic arch of real Sempertex products (R-12 in 970 Reflex Dorado, 080 Fashion Negro,
// 005 Fashion Blanco; every colour exists in R-12 in contracts/domain/v1/sempertex/tabla-color.json). The viewer picture is a
// Cycles render of that arch (pictures-infra/boceto-lab-2/estructuras-3d), the catalogue cards use real renders and the
// Sempertex reference photos already shipped in public/. Counts are illustrative and add up (28 quartets x 4 = 112).
import * as React from "react";
import { motion } from "motion/react";
import { Hand, MousePointer2, MoveVertical, RotateCw, Ruler, Scan, Sparkles } from "lucide-react";
import { Breadcrumb, BreadcrumbItem, BreadcrumbLink, BreadcrumbList, BreadcrumbPage, BreadcrumbSeparator } from "@bitacora/ui/components/ui/breadcrumb";
import { Button } from "@bitacora/ui/components/ui/button";
import { useMockup } from "@kit/mockup";
export { default as imgArcoClasico } from "./img/arco-clasico.jpg";
import fotoVisor from "./img/visor-arco-clasico.jpg";
import imgArcoClasico from "./img/arco-clasico.jpg";
import imgArcoOrganico from "./img/arco-organico.jpg";
import imgSemiColOrg from "./img/semiarco-columna-organico.jpg";
import imgSemiColCla from "./img/semiarco-columna-clasico.jpg";
import imgSemiOrg from "./img/semiarco-organico.jpg";
import imgRueda from "./img/rueda.jpg";
import imgIdeaAro from "./img/idea-aro-blanco-dorado-nude.jpg";
import imgIdeaGuirnalda from "./img/idea-guirnalda-salvia-flores.jpg";
import imgIdeaNavidad from "./img/idea-aro-navideno-salvia.jpg";
import imgIdeaSemiarco from "./img/idea-semiarco-reflex.jpg";

// ---------------------------------------------------------------------------------------------------------------- data

export type Codigo = "970" | "080" | "005";
/** Real Sempertex references (code, full name, balloon colour from tabla-color.json). */
export const COLORES: Record<Codigo, { nombre: string; hex: string; acabado: string }> = {
  "970": { nombre: "Reflex Dorado", hex: "#a08344", acabado: "cromado" },
  "080": { nombre: "Fashion Negro", hex: "#1b1b1b", acabado: "mate" },
  "005": { nombre: "Fashion Blanco", hex: "#ffffff", acabado: "mate" },
};
export const ESCENA = { nombre: "Arco clásico dorado", sala: "6 × 5 × 3,2 m", piezas: 1, globos: 112 };
export const PIEZA = { nombre: "Arco clásico", tipo: "Arco · clásico de cuartetos", ancho: "2,6 m", alto: "2,45 m", formato: "R-12", inflado: "25 cm", cuartetos: 28, globos: 112, patron: "Espiral" };
export const LISTA: ReadonlyArray<{ cantidad: number; formato: string; codigo: Codigo }> = [
  { cantidad: 48, formato: "R-12", codigo: "970" },
  { cantidad: 32, formato: "R-12", codigo: "080" },
  { cantidad: 32, formato: "R-12", codigo: "005" },
];
/** Quartet 14 (the crown of the arch) and its four balloons. */
export const CUARTETO = { nombre: "Cuarteto 14", posicion: "corona del arco", globos: ["970", "080", "970", "005"] as Codigo[] };
export const GLOBO_ELEGIDO = 2; // 1-based: balloon 2 of quartet 14

export const FORMAS: ReadonlyArray<{ id: string; nombre: string; detalle: string; img: string }> = [
  { id: "arco-clasico", nombre: "Arco clásico", detalle: "Cuartetos en espiral", img: imgArcoClasico },
  { id: "arco-organico", nombre: "Arco orgánico", detalle: "Globos de varios tamaños", img: imgArcoOrganico },
  { id: "semiarco-columna-org", nombre: "Semiarco y columna", detalle: "Orgánico", img: imgSemiColOrg },
  { id: "semiarco-columna-cla", nombre: "Semiarco y columna", detalle: "Clásico", img: imgSemiColCla },
  { id: "semiarco-org", nombre: "Semiarco", detalle: "Orgánico", img: imgSemiOrg },
  { id: "rueda", nombre: "Aro con base", detalle: "Orgánico", img: imgRueda },
];
export const IDEAS: ReadonlyArray<{ nombre: string; img: string }> = [
  { nombre: "Aro blanco, dorado y nude", img: imgIdeaAro },
  { nombre: "Guirnalda verde salvia con flores", img: imgIdeaGuirnalda },
  { nombre: "Aro navideño verde salvia", img: imgIdeaNavidad },
  { nombre: "Semiarco orgánico con reflex", img: imgIdeaSemiarco },
];
export const SECCIONES_ANADIR = ["Estructuras", "Decoraciones", "Utilería", "Ideas"] as const;

export type Estado = "escena" | "pieza" | "modulo" | "forma" | "vacia";
export const ESTADOS = [
  { id: "escena", label: "Escena, nada elegido" },
  { id: "pieza", label: "Estructura elegida" },
  { id: "modulo", label: "Módulo › globo elegido" },
  { id: "forma", label: "Crear forma guiada" },
  { id: "vacia", label: "Escena vacía" },
];
export const VISTAS = [
  { id: "escritorio", label: "Escritorio 1440" },
  { id: "tablet", label: "Tablet 820 (vertical)" },
];
export function useEstado(): { estado: Estado; tablet: boolean } {
  const { view, state } = useMockup();
  return { estado: (state || "escena") as Estado, tablet: view === "tablet" };
}

// ------------------------------------------------------------------------------------------------------------ frames

/** Desktop 1440 x 900 or tablet 820 x 1180, drawn at real size; the page scrolls when the window is smaller. */
export function Marco({ tablet, nota, children }: { tablet: boolean; nota: string; children: React.ReactNode }) {
  const w = tablet ? 820 : 1440;
  const h = tablet ? 1180 : 900;
  return (
    <div className="min-h-[calc(100svh-var(--mockup-bar-h))] overflow-auto bg-muted px-6 py-6">
      <p className="mx-auto mb-3 text-xs text-muted-foreground" style={{ width: w }}>{nota} · {w} × {h} px · datos de ejemplo</p>
      <div className="relative mx-auto overflow-hidden rounded-md border border-border bg-card text-foreground shadow-sm" style={{ width: w, height: h }} data-marco>
        {children}
      </div>
    </div>
  );
}

const PESTANAS_APP = ["Chat", "Contador", "Calculadora", "Taller 3D", "Boceto"];
/** The app's real tool tabs (PestanasTaller) — the left block of the single 48 px row on desktop, its own row on tablet. */
export function PestanasApp({ tablet }: { tablet: boolean }) {
  return (
    <nav aria-label="Herramientas" className={`flex h-12 shrink-0 border-b border-border bg-card ${tablet ? "w-full" : "w-[24rem] border-r"}`}>
      {PESTANAS_APP.map((p) => (
        <a key={p} href="#" aria-current={p === "Taller 3D" ? "page" : undefined} onClick={(e) => e.preventDefault()}
          className={`flex flex-1 items-center justify-center border-t-[3px] px-1 text-[13px] font-semibold ${p === "Taller 3D" ? "border-t-foreground text-foreground" : "border-t-transparent text-muted-foreground hover:text-foreground"}`}>
          {p}
        </a>
      ))}
    </nav>
  );
}
export function Avatar() {
  return <span aria-label="Tu cuenta" className="grid size-8 shrink-0 place-items-center rounded-full bg-secondary text-xs font-semibold text-foreground">DT</span>;
}

// ------------------------------------------------------------------------------------------------------------ pieces

export function Muestra({ codigo, size = 18, elegida = false }: { codigo: Codigo; size?: number; elegida?: boolean }) {
  const c = COLORES[codigo];
  const brillo = codigo === "970" ? "radial-gradient(circle at 32% 30%, #f6e3a6 0, #c9a24f 32%, #7a5b22 100%)" : codigo === "080" ? "radial-gradient(circle at 32% 30%, #6b6b6b 0, #1b1b1b 45%, #000 100%)" : "radial-gradient(circle at 32% 30%, #fff 0, #f4f2ef 55%, #d9d4cd 100%)";
  return (
    <span aria-hidden className={`inline-block shrink-0 rounded-full ${elegida ? "ring-2 ring-foreground ring-offset-2 ring-offset-card" : "ring-1 ring-black/15"}`}
      style={{ width: size, height: size, background: brillo }} title={`${codigo} ${c.nombre}`} />
  );
}
export function NombreColor({ codigo, formato }: { codigo: Codigo; formato?: string }) {
  return (
    <span className="inline-flex min-w-0 items-center gap-2">
      <Muestra codigo={codigo} />
      <span className="truncate">{formato ? `${formato} · ` : ""}{COLORES[codigo].nombre}</span>
      <span className="font-mono text-xs text-muted-foreground">{codigo}</span>
    </span>
  );
}

/** Lines of the shopping list, numbers right-aligned in tabular figures. */
export function FilasLista({ compacta = false }: { compacta?: boolean }) {
  return (
    <ul className="flex flex-col">
      {LISTA.map((l) => (
        <li key={l.codigo} className={`flex items-center gap-3 border-b border-border last:border-b-0 ${compacta ? "py-1.5 text-[13px]" : "py-2 text-sm"}`}>
          <span className="min-w-0 flex-1"><NombreColor codigo={l.codigo} formato={l.formato} /></span>
          <span className="font-mono tabular-nums">{l.cantidad}</span>
        </li>
      ))}
      <li className={`flex items-center justify-between pt-2 font-medium ${compacta ? "text-[13px]" : "text-sm"}`}><span>Total</span><span className="font-mono tabular-nums">{ESCENA.globos} globos</span></li>
    </ul>
  );
}

/** Structure > module > balloon, the hierarchy the engine adds; each crumb selects that level. */
export function Migas({ estado, compacta = false }: { estado: Estado; compacta?: boolean }) {
  const niveles = estado === "modulo" ? ["Escena", PIEZA.nombre, CUARTETO.nombre, `Globo ${GLOBO_ELEGIDO}`] : estado === "pieza" ? ["Escena", PIEZA.nombre] : ["Escena"];
  return (
    <Breadcrumb aria-label="Nivel de selección">
      <BreadcrumbList className={compacta ? "text-[13px]" : "text-sm"}>
        {niveles.map((n, i) => (
          <React.Fragment key={n}>
            {i > 0 && <BreadcrumbSeparator />}
            <BreadcrumbItem>
              {i === niveles.length - 1 ? <BreadcrumbPage className="font-medium">{n}</BreadcrumbPage> : <BreadcrumbLink href="#" onClick={(e) => e.preventDefault()}>{n}</BreadcrumbLink>}
            </BreadcrumbItem>
          </React.Fragment>
        ))}
      </BreadcrumbList>
    </Breadcrumb>
  );
}

// ------------------------------------------------------------------------------------------------------------ viewer

/**
 * The 3D viewer. The picture is "cover"-sized inside a size container, so overlays placed in % of the picture stay on the
 * balloons at any frame size. Selection is drawn as in the engine: a thin box for a structure, a ring for a module and a
 * dot for the chosen balloon. «forma» shows the ghost sketch of the guided flow over an empty room.
 */
export function Visor({ estado, children, etiqueta = true }: { estado: Estado; children?: React.ReactNode; etiqueta?: boolean }) {
  const vacia = estado === "vacia" || estado === "forma";
  return (
    <div className="relative h-full w-full overflow-hidden bg-[#efe6da]" style={{ containerType: "size" }} role="img"
      aria-label={vacia ? "Visor 3D: sala vacía" : "Visor 3D: arco clásico de globos dorados, negros y blancos"}>
      <div className="absolute left-1/2 top-1/2 -translate-x-1/2 -translate-y-1/2" style={{ width: "max(100cqw, 133.4cqh)", aspectRatio: "1100 / 825" }}>
        {vacia ? <SalaVacia /> : <img src={fotoVisor} alt="" className="absolute inset-0 h-full w-full select-none" draggable={false} />}
        {estado === "pieza" && (
          <motion.div initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 0.18 }}
            className="absolute rounded-sm border border-dashed border-foreground/70" style={{ left: "20.5%", top: "12.5%", width: "59%", height: "77%" }}>
            {etiqueta && <span className="absolute -top-7 left-0 whitespace-nowrap rounded bg-foreground px-2 py-0.5 text-xs font-medium text-background">{PIEZA.nombre} · {PIEZA.ancho} × {PIEZA.alto}</span>}
          </motion.div>
        )}
        {estado === "modulo" && (
          <>
            <div className="absolute bg-black/25" style={{ inset: 0, maskImage: "radial-gradient(ellipse 7% 8% at 52.5% 20%, transparent 98%, #000 100%)", WebkitMaskImage: "radial-gradient(ellipse 7% 8% at 52.5% 20%, transparent 98%, #000 100%)" }} />
            <motion.div initial={{ scale: 1.15, opacity: 0 }} animate={{ scale: 1, opacity: 1 }} transition={{ type: "spring", stiffness: 380, damping: 30 }}
              className="absolute rounded-full border-2 border-white shadow-[0_0_0_1px_rgba(0,0,0,.35)]" style={{ left: "45.5%", top: "12%", width: "14%", height: "16%" }} />
            <span className="absolute size-3 -translate-x-1/2 -translate-y-1/2 rounded-full border-2 border-white bg-foreground" style={{ left: "55%", top: "17.5%" }} aria-hidden />
            {etiqueta && <span className="absolute whitespace-nowrap rounded bg-foreground px-2 py-0.5 text-xs font-medium text-background" style={{ left: "45.5%", top: "5.5%" }}>{CUARTETO.nombre} · globo {GLOBO_ELEGIDO}</span>}
          </>
        )}
        {estado === "forma" && <BocetoFantasma />}
      </div>
      {children}
    </div>
  );
}

function SalaVacia() {
  return (
    <div className="absolute inset-0" style={{ background: "linear-gradient(180deg,#f3ebe0 0%,#eee4d6 76%,#e3d7c6 76.3%,#ddd0bd 100%)" }}>
      <div className="absolute inset-x-0" style={{ top: "76%", height: 1, background: "rgba(0,0,0,.08)" }} />
      <svg className="absolute inset-0 h-full w-full" viewBox="0 0 1100 825" aria-hidden>
        {Array.from({ length: 12 }, (_, i) => <line key={i} x1={i * 100} y1={630} x2={550 + (i * 100 - 550) * 1.9} y2={825} stroke="rgba(0,0,0,.06)" />)}
      </svg>
    </div>
  );
}

/** Ghost sketch of a classic arch 2,6 x 2,45 m with its measure lines (guided shape flow, step 2). */
function BocetoFantasma() {
  const q = Array.from({ length: 28 }, (_, i) => i);
  // half-ellipse-ish arch from (300,630) up to (550,160) down to (800,630) in picture coordinates
  const punto = (t: number) => {
    const a = Math.PI * (1 - t);
    return { x: 550 + 250 * Math.cos(a), y: 630 - 470 * Math.pow(Math.sin(a), 0.55) };
  };
  return (
    <motion.svg className="absolute inset-0 h-full w-full" viewBox="0 0 1100 825" aria-hidden initial={{ opacity: 0 }} animate={{ opacity: 1 }} transition={{ duration: 0.35 }}>
      {q.map((i) => {
        const p = punto(i / 27);
        return <circle key={i} cx={p.x} cy={p.y} r={21} fill="rgba(28,20,37,.06)" stroke="rgba(28,20,37,.55)" strokeDasharray="4 4" strokeWidth={1.5} />;
      })}
      <g stroke="rgba(28,20,37,.7)" strokeWidth={1.2} fill="none">
        <line x1={279} y1={690} x2={821} y2={690} /><line x1={279} y1={680} x2={279} y2={700} /><line x1={821} y1={680} x2={821} y2={700} />
        <line x1={870} y1={139} x2={870} y2={651} /><line x1={860} y1={139} x2={880} y2={139} /><line x1={860} y1={651} x2={880} y2={651} />
      </g>
      <g fontFamily="var(--ui-font-sans)" fontSize={20} fill="#1c1425" fontWeight={600}>
        <rect x={505} y={676} width={90} height={28} rx={6} fill="#fff" /><text x={550} y={697} textAnchor="middle">2,6 m</text>
        <rect x={880} y={381} width={90} height={28} rx={6} fill="#fff" /><text x={925} y={402} textAnchor="middle">2,45 m</text>
      </g>
    </motion.svg>
  );
}

/** Floating viewer tools: the current four drag tools, the fixed views, measures, realistic mode and frame-all. */
export function HerramientasVisor({ vertical = false, compacta = false }: { vertical?: boolean; compacta?: boolean }) {
  const [h, setH] = React.useState("mover");
  const [v, setV] = React.useState("3D");
  const herramientas = [
    { id: "mover", label: "Elegir y mover", icon: <MousePointer2 /> },
    { id: "girar", label: "Girar", icon: <RotateCw /> },
    { id: "altura", label: "Subir o bajar", icon: <MoveVertical /> },
    { id: "camara", label: "Mover la vista", icon: <Hand /> },
  ];
  return (
    <div role="toolbar" aria-label="Herramientas del visor" className={`pointer-events-auto flex items-center gap-0.5 rounded-lg border border-border bg-card p-1 shadow-sm ${vertical ? "flex-col" : ""}`}>
      {herramientas.map((t) => (
        <Button key={t.id} size="icon" variant={h === t.id ? "secondary" : "ghost"} aria-pressed={h === t.id} aria-label={t.label} title={t.label} onClick={() => setH(t.id)}
          className={h === t.id ? "bg-foreground text-background hover:bg-foreground/90" : ""}>{t.icon}</Button>
      ))}
      <span aria-hidden className={vertical ? "my-1 h-px w-5 bg-border" : "mx-1 h-5 w-px bg-border"} />
      {!compacta && ["Frente", "Arriba", "3D"].map((x) => (
        <Button key={x} size="sm" variant={v === x ? "secondary" : "ghost"} aria-pressed={v === x} onClick={() => setV(x)} className="px-2 text-xs">{x}</Button>
      ))}
      {!compacta && <span aria-hidden className={vertical ? "my-1 h-px w-5 bg-border" : "mx-1 h-5 w-px bg-border"} />}
      <Button size="icon" variant="ghost" aria-label="Mostrar medidas" title="Mostrar medidas"><Ruler /></Button>
      <Button size="icon" variant="ghost" aria-label="Modo realista" title="Modo realista"><Sparkles /></Button>
      <Button size="icon" variant="ghost" aria-label="Encuadrar todo" title="Encuadrar todo"><Scan /></Button>
    </div>
  );
}

export function ContadorVisor() {
  return <span className="rounded-md border border-border bg-card px-2.5 py-1 text-xs text-muted-foreground shadow-sm"><b className="font-mono font-medium text-foreground">1</b> pieza · <b className="font-mono font-medium text-foreground">112</b> globos</span>;
}

