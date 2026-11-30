// Proposal B — «Visor pleno y barra de abajo»: the viewer takes the whole width; everything you edit lives in ONE contextual
// dock along the bottom whose columns change with the selection level (scene → catalogue strip and summary; structure →
// measures, balloons, colours, place; module → quartet, balloon colour, scope; guided shape → its three steps in a row).
// The outline is a «Capas» panel on demand, the breadcrumb floats top-left, the AI is a request box over the viewer.
import * as React from "react";
import { AnimatePresence, motion } from "motion/react";
import { Copy, Layers, MoreHorizontal, Paintbrush, Plus, SunMedium, X } from "lucide-react";
import { Button } from "@bitacora/ui/components/ui/button";
import { Slider } from "@bitacora/ui/components/ui/slider";
import { mountMockup } from "@kit/mockup";
import { Avatar, COLORES, CUARTETO, ContadorVisor, ESCENA, ESTADOS, FORMAS, GLOBO_ELEGIDO, HerramientasVisor, IDEAS, LISTA, Marco, Migas, Muestra, NombreColor, PIEZA, PestanasApp, VISTAS, Visor, useEstado, type Codigo, type Estado } from "./comun";
import { ArbolEscena, BotonAyuda, BotonExportar, BotonFoto, BotonLista, BuscarCatalogo, Campo, DeshacerRehacer, EstadoGuardado, NombreEscena, PedirIA } from "./paneles";

const resorte = { type: "spring" as const, stiffness: 420, damping: 34 }; // this direction moves things up from the dock

function BarraEscena({ tablet }: { tablet: boolean }) {
  return (
    <header className="flex h-12 min-w-0 flex-1 items-center gap-2 border-b border-border bg-card px-3">
      <NombreEscena compacta={tablet} />{!tablet && <EstadoGuardado />}
      <span aria-hidden className="mx-1 h-5 w-px bg-border" /><DeshacerRehacer />
      <div className="flex-1" />
      <BotonFoto solo={tablet} /><BotonExportar /><BotonLista corto={tablet} />{!tablet && <BotonAyuda />}<Avatar />
    </header>
  );
}

/** One column of the dock: a small heading over its controls, columns separated by a hairline. */
function Col({ titulo, children, ancho, tablet }: { titulo: string; children: React.ReactNode; ancho?: number; tablet: boolean }) {
  return (
    <section className={`flex min-w-0 flex-col gap-2.5 ${tablet ? "border-b border-border p-4" : "border-r border-border px-5 py-4 last:border-r-0"}`} style={!tablet && ancho ? { width: ancho, flex: "none" } : { flex: 1 }}>
      <h3 className="text-xs font-semibold text-muted-foreground">{titulo}</h3>
      {children}
    </section>
  );
}
function Seg({ opciones, valor }: { opciones: string[]; valor: string }) {
  return (
    <div role="radiogroup" className="inline-flex gap-1 rounded-lg bg-muted p-[3px]">
      {opciones.map((o) => <button key={o} type="button" role="radio" aria-checked={o === valor} className={`h-7 rounded-md px-2.5 text-xs font-medium ${o === valor ? "bg-card shadow-sm" : "text-muted-foreground"}`}>{o}</button>)}
    </div>
  );
}
function Tira({ items, elegido }: { items: { nombre: string; detalle: string; img: string }[]; elegido?: string }) {
  return (
    <ul className="flex gap-2 overflow-x-auto pb-1">
      {items.map((f) => (
        <li key={f.nombre + f.detalle} className="w-[118px] shrink-0">
          <button type="button" aria-pressed={elegido === f.nombre + f.detalle} className={`flex w-full flex-col gap-1 rounded-lg border p-1 text-left ${elegido === f.nombre + f.detalle ? "border-foreground" : "border-border hover:border-foreground/40"}`}>
            <img src={f.img} alt="" className="h-[66px] w-full rounded-md object-cover" />
            <span className="truncate px-0.5 text-xs font-medium">{f.nombre}</span>
            <span className="truncate px-0.5 text-[11px] text-muted-foreground">{f.detalle}</span>
          </button>
        </li>
      ))}
    </ul>
  );
}

function Dock({ estado, tablet }: { estado: Estado; tablet: boolean }) {
  const t = tablet;
  let cols: React.ReactNode;
  if (estado === "escena" || estado === "vacia") {
    cols = (
      <>
        <Col titulo="Añadir a la escena" tablet={t}>
          <div className="flex items-center gap-2"><div className="w-64"><BuscarCatalogo /></div><Seg opciones={["Estructuras", "Decoraciones", "Utilería", "Ideas"]} valor="Estructuras" /><Button size="sm" variant="ghost">Más orígenes…</Button></div>
          <Tira items={[...FORMAS.slice(0, 4), ...IDEAS.slice(0, 2).map((i) => ({ nombre: i.nombre, detalle: "Idea de sempertex.com", img: i.img }))]} />
        </Col>
        <Col titulo="Escena" ancho={340} tablet={t}>
          {estado === "vacia" ? <p className="text-sm">La sala está vacía: elige una forma de la tira o arrástrala al visor.</p> : (
            <>
              <p className="text-sm"><b className="font-mono font-medium">1</b> pieza · <b className="font-mono font-medium">112</b> globos · sala {ESCENA.sala}</p>
              <div className="flex items-center gap-2 text-[13px]"><span className="text-muted-foreground">Colores</span>{LISTA.map((l) => <Muestra key={l.codigo} codigo={l.codigo} size={20} />)}<Button size="sm" variant="ghost">Cambiar</Button></div>
            </>
          )}
          <Button size="sm" variant="outline" className="w-fit"><SunMedium />Sala y ambiente</Button>
        </Col>
      </>
    );
  } else if (estado === "pieza") {
    cols = (
      <>
        <Col titulo="Estructura" ancho={250} tablet={t}>
          <p className="text-base font-semibold leading-tight">{PIEZA.nombre}</p>
          <p className="text-xs text-muted-foreground">{PIEZA.tipo} · {PIEZA.globos} globos</p>
          <div className="flex gap-1"><Button size="sm" variant="ghost"><Paintbrush />Pintar</Button><Button size="sm" variant="ghost"><Copy />Duplicar</Button><Button size="icon-sm" variant="ghost" aria-label="Más acciones"><MoreHorizontal /></Button></div>
        </Col>
        <Col titulo="Medidas" ancho={260} tablet={t}>
          <Campo label="Ancho" valor={PIEZA.ancho}><Slider defaultValue={[52]} aria-label="Ancho" /></Campo>
          <Campo label="Alto" valor={PIEZA.alto}><Slider defaultValue={[49]} aria-label="Alto" /></Campo>
        </Col>
        <Col titulo="Globos y patrón" ancho={250} tablet={t}>
          <Campo label="Formato"><Seg opciones={["R-9", "R-12"]} valor="R-12" /></Campo>
          <Campo label="Patrón"><Seg opciones={["Espiral", "Franjas", "Liso"]} valor="Espiral" /></Campo>
        </Col>
        <Col titulo="Colores en orden" tablet={t}>
          <div className="flex flex-wrap gap-2">{(["970", "080", "970", "005"] as Codigo[]).map((c, i) => <button key={i} type="button" className="flex h-9 items-center gap-2 rounded-md border border-border px-2 text-xs hover:bg-muted"><span className="font-mono text-muted-foreground">{i + 1}</span><Muestra codigo={c} />{COLORES[c].nombre}</button>)}</div>
          <Campo label="Lugar"><Seg opciones={["Piso", "Pared", "Techo", "Suelta"]} valor="Piso" /></Campo>
        </Col>
      </>
    );
  } else if (estado === "modulo") {
    cols = (
      <>
        <Col titulo="Módulo" ancho={250} tablet={t}>
          <div className="flex items-center gap-3"><div className="grid grid-cols-2 gap-1 rounded-lg bg-muted p-1.5">{CUARTETO.globos.map((c, i) => <Muestra key={i} codigo={c} size={20} elegida={i + 1 === GLOBO_ELEGIDO} />)}</div>
            <div><p className="text-base font-semibold leading-tight">{CUARTETO.nombre}</p><p className="text-xs text-muted-foreground">{CUARTETO.posicion} · 4 globos</p></div></div>
        </Col>
        <Col titulo={`Globo ${GLOBO_ELEGIDO}`} ancho={330} tablet={t}>
          <NombreColor codigo="080" formato="R-12" />
          <div className="flex items-center gap-2">{(["970", "080", "005"] as Codigo[]).map((c) => <button key={c} type="button" role="radio" aria-checked={c === "080"} aria-label={COLORES[c].nombre} className="rounded-full p-0.5"><Muestra codigo={c} size={26} elegida={c === "080"} /></button>)}<Button size="sm" variant="outline">Otro color…</Button></div>
        </Col>
        <Col titulo="Aplicar el cambio a" tablet={t}>
          <Seg opciones={["Este globo", "Este cuarteto", "Cada 2", "Todos"]} valor="Este globo" />
          <p className="text-xs text-muted-foreground">«Todos» cambia el globo 2 en los 28 cuartetos.</p>
        </Col>
      </>
    );
  } else {
    cols = (
      <>
        <Col titulo="1 · Forma" tablet={t}><Tira items={[...FORMAS]} elegido="Arco clásicoCuartetos en espiral" /></Col>
        <Col titulo="2 · Medidas" ancho={250} tablet={t}>
          <Campo label="Ancho entre patas" valor="2,6 m"><Slider defaultValue={[52]} aria-label="Ancho entre patas" /></Campo>
          <Campo label="Alto" valor="2,45 m"><Slider defaultValue={[49]} aria-label="Alto" /></Campo>
        </Col>
        <Col titulo="3 · Globos" ancho={250} tablet={t}>
          <Campo label="Formato"><Seg opciones={["R-9", "R-12"]} valor="R-12" /></Campo>
          <p className="text-[13px]"><b className="font-mono font-medium">28</b> cuartetos · <b className="font-mono font-medium">112</b> globos</p>
          <div className="flex gap-2"><Button size="sm" variant="ghost">Cancelar</Button><Button size="sm"><Plus />Crear arco</Button></div>
        </Col>
      </>
    );
  }
  return (
    <AnimatePresence mode="wait" initial={false}>
      <motion.div key={estado} initial={{ y: 18, opacity: 0 }} animate={{ y: 0, opacity: 1 }} exit={{ y: 8, opacity: 0 }} transition={resorte}
        className={`flex bg-card ${tablet ? "flex-col" : "h-full"}`}>
        {cols}
      </motion.div>
    </AnimatePresence>
  );
}

function SobreVisor({ estado, tablet }: { estado: Estado; tablet: boolean }) {
  const [capas, setCapas] = React.useState(estado === "modulo");
  return (
    <>
      <div className="absolute left-3 top-3 flex items-center gap-2">
        <Button size="sm" variant="outline" className="bg-card" aria-pressed={capas} onClick={() => setCapas(!capas)}><Layers />Capas</Button>
        {estado !== "forma" && <div className="rounded-md border border-border bg-card px-2.5 py-1 shadow-sm"><Migas estado={estado} compacta /></div>}
        {estado === "forma" && <span className="rounded-md border border-border bg-card px-2.5 py-1 text-[13px] font-medium shadow-sm">Nueva forma · el boceto sigue a las medidas</span>}
      </div>
      <AnimatePresence>
        {capas && (
          <motion.aside initial={{ opacity: 0, y: -6 }} animate={{ opacity: 1, y: 0 }} exit={{ opacity: 0, y: -6 }} transition={resorte} aria-label="Capas de la escena"
            className="absolute left-3 top-14 w-72 rounded-lg border border-border bg-card p-2 shadow-md">
            <div className="flex items-center justify-between px-1 pb-1"><h3 className="text-[13px] font-semibold">Capas</h3><Button size="icon-xs" variant="ghost" aria-label="Cerrar capas" onClick={() => setCapas(false)}><X /></Button></div>
            <ArbolEscena estado={estado} />
          </motion.aside>
        )}
      </AnimatePresence>
      <div className={`absolute ${tablet ? "right-3 top-3" : "left-3 top-1/2 -translate-y-1/2"}`}><HerramientasVisor vertical compacta={tablet} /></div>
      <div className="absolute bottom-3 left-3">{estado !== "vacia" && estado !== "forma" && <ContadorVisor />}</div>
      <div className={`absolute bottom-3 right-3 rounded-lg border border-border bg-card p-2 shadow-md ${tablet ? "w-[360px]" : "w-[420px]"}`}><PedirIA compacta alcance={estado === "modulo" ? CUARTETO.nombre : estado === "pieza" ? PIEZA.nombre : "Escena entera"} /></div>
    </>
  );
}

function App() {
  const { estado, tablet } = useEstado();
  return (
    <Marco tablet={tablet} nota="B · Visor pleno y barra de abajo">
      <div className="flex h-full flex-col">
        {tablet ? <><PestanasApp tablet /><BarraEscena tablet /></> : <div className="flex"><PestanasApp tablet={false} /><BarraEscena tablet={false} /></div>}
        <main className="relative min-h-0 flex-1"><Visor estado={estado}><SobreVisor estado={estado} tablet={tablet} /></Visor></main>
        <div aria-label="Propiedades de lo elegido" role="region" className={`shrink-0 overflow-y-auto border-t border-border ${tablet ? "h-[400px]" : "h-[214px]"}`}><Dock estado={estado} tablet={tablet} /></div>
      </div>
    </Marco>
  );
}

mountMockup(App, { title: "Taller 3D · B · Visor pleno y barra de abajo", views: VISTAS, states: ESTADOS });
