// Proposal A — «Mesa de trabajo»: three fixed columns. Left: the scene outline and the catalogue as two tabs (replaces the
// four-icon rail). Centre: the viewer under a context bar with the selection breadcrumb. Right: ONE properties column for
// whatever is selected (scene, structure, module, balloon, or the guided shape being created), with the AI request docked at
// its foot instead of competing as a tab. No «Editar sola» mode: the breadcrumb levels replace it.
import { AnimatePresence, motion } from "motion/react";
import { Copy, MoreHorizontal, Paintbrush, Plus, SunMedium } from "lucide-react";
import { Button } from "@bitacora/ui/components/ui/button";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@bitacora/ui/components/ui/tabs";
import { mountMockup } from "@kit/mockup";
import { ContadorVisor, ESCENA, ESTADOS, FilasLista, HerramientasVisor, Marco, Migas, PestanasApp, Avatar, PIEZA, CUARTETO, VISTAS, Visor, useEstado, type Estado } from "./comun";
import {
  ArbolEscena, BotonAyuda, BotonExportar, BotonFoto, BotonLista, BuscarCatalogo, DeshacerRehacer, EscenaVacia, EstadoGuardado, FormaGuiada,
  NombreEscena, OrigenesAnadir, PedirIA, PropiedadesModulo, PropiedadesPieza, Seccion, TarjetasCatalogo,
} from "./paneles";

const corte = { duration: 0.14, ease: [0.2, 0, 0, 1] as const }; // quick cuts: this direction never slides

function BarraEscena({ tablet }: { tablet: boolean }) {
  return (
    <header className="flex h-12 min-w-0 flex-1 items-center gap-2 border-b border-border bg-card px-3">
      <NombreEscena compacta={tablet} />
      {!tablet && <EstadoGuardado />}
      <span aria-hidden className="mx-1 h-5 w-px bg-border" />
      <DeshacerRehacer />
      <div className="flex-1" />
      <BotonFoto solo={tablet} />
      <BotonExportar />
      <BotonLista corto={tablet} />
      {!tablet && <BotonAyuda />}
      <Avatar />
    </header>
  );
}

function ColumnaIzquierda({ estado }: { estado: Estado }) {
  const inicial = estado === "forma" || estado === "vacia" ? "anadir" : "escena";
  return (
    <Tabs defaultValue={inicial} className="flex min-h-0 flex-1 flex-col gap-0">
      <div className="border-b border-border px-3 pt-2">
        <TabsList variant="line" className="w-full">
          <TabsTrigger value="escena">Escena</TabsTrigger>
          <TabsTrigger value="anadir">Añadir</TabsTrigger>
        </TabsList>
      </div>
      <TabsContent value="escena" className="min-h-0 flex-1 overflow-y-auto p-2">
        <ArbolEscena estado={estado} />
        {estado === "vacia" && <EscenaVacia />}
      </TabsContent>
      <TabsContent value="anadir" className="flex min-h-0 flex-1 flex-col gap-3 overflow-y-auto p-3">
        <BuscarCatalogo />
        <div className="flex flex-wrap gap-1" role="tablist" aria-label="Qué añadir">
          {["Estructuras", "Decoraciones", "Utilería", "Ideas"].map((s, i) => (
            <button key={s} type="button" role="tab" aria-selected={i === 0} className={`h-7 rounded-md px-2 text-xs font-medium ${i === 0 ? "bg-secondary text-foreground" : "text-muted-foreground hover:text-foreground"}`}>{s}</button>
          ))}
        </div>
        <p className="text-xs text-muted-foreground">Arrastra una tarjeta al visor o tócala para crearla con medidas.</p>
        <TarjetasCatalogo columnas={2} />
        <OrigenesAnadir />
      </TabsContent>
    </Tabs>
  );
}

function BarraContexto({ estado, tablet }: { estado: Estado; tablet: boolean }) {
  return (
    <div className="flex h-11 shrink-0 items-center gap-2 border-b border-border bg-card px-3">
      {estado === "forma" ? <span className="text-sm font-medium">Nueva forma · Arco clásico</span> : <Migas estado={estado} compacta={tablet} />}
      <div className="flex-1" />
      {(estado === "pieza" || estado === "modulo") && (
        <>
          <Button size="sm" variant="ghost"><Paintbrush />Pintar</Button>
          <Button size="sm" variant="ghost"><Copy />Duplicar</Button>
          <Button size="icon-sm" variant="ghost" aria-label="Más acciones: colgar decoración, ocultar, aislar, guardar en mi biblioteca, eliminar"><MoreHorizontal /></Button>
        </>
      )}
      {estado === "forma" && (<><Button size="sm" variant="ghost">Cancelar</Button><Button size="sm"><Plus />Crear arco</Button></>)}
    </div>
  );
}

function Propiedades({ estado }: { estado: Estado }) {
  const titulo = estado === "modulo" ? CUARTETO.nombre : estado === "pieza" ? PIEZA.nombre : estado === "forma" ? "Crear forma" : "Escena";
  const sub = estado === "modulo" ? `Módulo de ${PIEZA.nombre}` : estado === "pieza" ? `${PIEZA.tipo} · ${PIEZA.globos} globos` : estado === "forma" ? "Elige, ajusta y crea" : `${ESCENA.nombre} · sala ${ESCENA.sala}`;
  return (
    <div className="flex min-h-0 flex-1 flex-col">
      <div className="border-b border-border px-4 py-3">
        <h2 className="text-base font-semibold leading-tight">{titulo}</h2>
        <p className="mt-0.5 text-xs text-muted-foreground">{sub}</p>
      </div>
      <AnimatePresence mode="wait" initial={false}>
        <motion.div key={estado} initial={{ opacity: 0 }} animate={{ opacity: 1 }} exit={{ opacity: 0 }} transition={corte} className="min-h-0 flex-1 overflow-y-auto">
          {estado === "pieza" && <PropiedadesPieza />}
          {estado === "modulo" && <PropiedadesModulo />}
          {estado === "forma" && <FormaGuiada paso={2} />}
          {(estado === "escena" || estado === "vacia") && (
            <>
              <Seccion titulo="Colores de la escena" accion={<Button size="sm" variant="ghost">Cambiar</Button>}>
                <p className="text-xs text-muted-foreground">Toca un color para cambiarlo en toda la escena.</p>
                {estado === "vacia" ? <p className="text-[13px] text-muted-foreground">Sin globos todavía.</p> : <FilasLista compacta />}
              </Seccion>
              <Seccion titulo="Sala y ambiente" accion={<Button size="sm" variant="ghost">Editar</Button>}>
                <div className="flex items-center gap-2 text-[13px]"><SunMedium aria-hidden className="size-4 text-muted-foreground" />Salón · {ESCENA.sala} · piso, paredes y techo</div>
              </Seccion>
            </>
          )}
        </motion.div>
      </AnimatePresence>
      <div className="border-t border-border bg-card p-3"><PedirIA alcance={estado === "modulo" ? CUARTETO.nombre : estado === "pieza" ? PIEZA.nombre : "Escena entera"} compacta /></div>
    </div>
  );
}

function VisorConCapas({ estado }: { estado: Estado }) {
  return (
    <Visor estado={estado}>
      <div className="pointer-events-none absolute inset-x-0 top-3 flex justify-center"><HerramientasVisor /></div>
      <div className="pointer-events-none absolute inset-x-3 bottom-3 flex items-end justify-between">
        {estado === "vacia" || estado === "forma" ? <span /> : <ContadorVisor />}
        <Button size="sm" variant="outline" className="pointer-events-auto bg-card"><SunMedium />Luz y lente</Button>
      </div>
    </Visor>
  );
}

function Escritorio({ estado }: { estado: Estado }) {
  return (
    <div className="flex h-full flex-col">
      <div className="flex"><PestanasApp tablet={false} /><BarraEscena tablet={false} /></div>
      <div className="flex min-h-0 flex-1">
        <aside aria-label="Escena y catálogo" className="flex w-[288px] shrink-0 flex-col border-r border-border bg-card"><ColumnaIzquierda estado={estado} /></aside>
        <main className="flex min-w-0 flex-1 flex-col"><BarraContexto estado={estado} tablet={false} /><div className="min-h-0 flex-1"><VisorConCapas estado={estado} /></div></main>
        <aside aria-label="Propiedades" className="flex w-[336px] shrink-0 flex-col border-l border-border bg-card"><Propiedades estado={estado} /></aside>
      </div>
    </div>
  );
}

/** Tablet portrait: the viewer on top, the two side columns side by side underneath (no hidden sheet). */
function Tablet({ estado }: { estado: Estado }) {
  return (
    <div className="flex h-full flex-col">
      <PestanasApp tablet />
      <BarraEscena tablet />
      <BarraContexto estado={estado} tablet />
      <div className="h-[520px] shrink-0"><VisorConCapas estado={estado} /></div>
      <div className="flex min-h-0 flex-1 border-t border-border">
        <aside aria-label="Escena y catálogo" className="flex w-[330px] shrink-0 flex-col border-r border-border"><ColumnaIzquierda estado={estado} /></aside>
        <aside aria-label="Propiedades" className="flex min-w-0 flex-1 flex-col"><Propiedades estado={estado} /></aside>
      </div>
    </div>
  );
}

function App() {
  const { estado, tablet } = useEstado();
  return (
    <Marco tablet={tablet} nota="A · Mesa de trabajo">
      {tablet ? <Tablet estado={estado} /> : <Escritorio estado={estado} />}
    </Marco>
  );
}

mountMockup(App, { title: "Taller 3D · A · Mesa de trabajo", views: VISTAS, states: ESTADOS });
