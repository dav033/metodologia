// Proposal D — «Hoja de armado viva»: the decoration is edited as a structured sheet next to the viewer. Every structure is
// a row with its measures, place, balloon count and colours; it opens into its modules and each module into its balloons
// (the engine's structure > module > balloon hierarchy IS the sheet). The selected row opens an inline editor; the shopping
// list is the sheet's always-visible footer. The viewer and the sheet share one selection. A guided shape is a draft row.
import * as React from "react";
import { AnimatePresence, motion } from "motion/react";
import { Camera, ChevronDown, ChevronRight, Copy, FileText, MoreHorizontal, Paintbrush, Plus, SunMedium } from "lucide-react";
import { Button } from "@bitacora/ui/components/ui/button";
import { Slider } from "@bitacora/ui/components/ui/slider";
import { Table, TableBody, TableCell, TableHead, TableHeader, TableRow } from "@bitacora/ui/components/ui/table";
import { mountMockup } from "@kit/mockup";
import { Avatar, COLORES, CUARTETO, ESCENA, ESTADOS, GLOBO_ELEGIDO, HerramientasVisor, LISTA, Marco, Muestra, NombreColor, PIEZA, PestanasApp, VISTAS, Visor, imgArcoClasico, useEstado, type Codigo, type Estado } from "./comun";
import { BotonAyuda, BotonExportar, Campo, DeshacerRehacer, EstadoGuardado, NombreEscena, PedirIA } from "./paneles";

const abrir = { duration: 0.22, ease: [0.3, 0, 0, 1] as const }; // rows unfold in place; nothing flies in from outside

function BarraEscena({ tablet }: { tablet: boolean }) {
  return (
    <header className="flex h-12 min-w-0 flex-1 items-center gap-2 border-b border-border bg-card px-3">
      <NombreEscena compacta={tablet} />{!tablet && <EstadoGuardado />}
      <span aria-hidden className="mx-1 h-5 w-px bg-border" /><DeshacerRehacer />
      <div className="flex-1" /><BotonExportar />{!tablet && <BotonAyuda />}<Avatar />
    </header>
  );
}

function Seg({ opciones, valor }: { opciones: string[]; valor: string }) {
  return (
    <div role="radiogroup" className="inline-flex gap-1 rounded-lg bg-muted p-[3px]">
      {opciones.map((o) => <button key={o} type="button" role="radio" aria-checked={o === valor} className={`h-7 rounded-md px-2.5 text-xs font-medium ${o === valor ? "bg-card shadow-sm" : "text-muted-foreground"}`}>{o}</button>)}
    </div>
  );
}
function Puntos({ codigos }: { codigos: Codigo[] }) {
  return <span className="inline-flex -space-x-1">{codigos.map((c, i) => <Muestra key={i} codigo={c} size={14} />)}</span>;
}

/** Inline editor under the selected row; colSpan covers the sheet. */
function Editor({ children }: { children: React.ReactNode }) {
  return (
    <TableRow className="hover:bg-transparent">
      <TableCell colSpan={5} className="bg-muted/50 p-0">
        <motion.div initial={{ height: 0, opacity: 0 }} animate={{ height: "auto", opacity: 1 }} transition={abrir} className="overflow-hidden">
          <div className="grid grid-cols-3 gap-5 px-4 py-4">{children}</div>
        </motion.div>
      </TableCell>
    </TableRow>
  );
}

function Fila({ nivel, nombre, medidas, lugar, globos, colores, abierta, elegida, borrador = false }: { nivel: number; nombre: React.ReactNode; medidas?: string; lugar?: string; globos?: number; colores?: Codigo[]; abierta?: boolean; elegida?: boolean; borrador?: boolean }) {
  return (
    <TableRow data-state={elegida ? "selected" : undefined} className={`${elegida ? "bg-secondary" : ""} ${borrador ? "border-dashed" : ""}`}>
      <TableCell className="py-2">
        <div className="flex items-center gap-1.5" style={{ paddingLeft: nivel * 18 }}>
          <span className="grid size-4 place-items-center text-muted-foreground">{abierta === undefined ? null : abierta ? <ChevronDown className="size-3.5" aria-hidden /> : <ChevronRight className="size-3.5" aria-hidden />}</span>
          <button type="button" aria-current={elegida || undefined} className={`text-left text-[13px] ${nivel === 0 ? "font-medium" : ""}`}>{nombre}</button>
        </div>
      </TableCell>
      <TableCell className="py-2 text-[13px] text-muted-foreground">{medidas}</TableCell>
      <TableCell className="py-2 text-[13px] text-muted-foreground">{lugar}</TableCell>
      <TableCell className="py-2 text-right font-mono text-[13px] tabular-nums">{globos}</TableCell>
      <TableCell className="py-2">{colores && <Puntos codigos={colores} />}</TableCell>
    </TableRow>
  );
}

function Hoja({ estado }: { estado: Estado }) {
  const hayArco = estado !== "vacia" && estado !== "forma";
  return (
    <Table aria-label="Hoja de la decoración">
      <TableHeader>
        <TableRow className="hover:bg-transparent">
          <TableHead className="h-8 text-xs font-normal">Pieza</TableHead><TableHead className="h-8 text-xs font-normal">Medidas</TableHead>
          <TableHead className="h-8 text-xs font-normal">Lugar</TableHead><TableHead className="h-8 text-right text-xs font-normal">Globos</TableHead><TableHead className="h-8 text-xs font-normal">Colores</TableHead>
        </TableRow>
      </TableHeader>
      <TableBody>
        <Fila nivel={0} nombre="Sala" medidas={ESCENA.sala} lugar="Salón claro" abierta={false} />
        {hayArco && (
          <>
            <Fila nivel={0} nombre={PIEZA.nombre} medidas={`${PIEZA.ancho} × ${PIEZA.alto}`} lugar="Piso" globos={112} colores={["970", "080", "005"]} abierta={estado !== "escena"} elegida={estado === "pieza"} />
            {estado === "pieza" && (
              <Editor>
                <div className="flex flex-col gap-3"><Campo label="Ancho" valor={PIEZA.ancho}><Slider defaultValue={[52]} aria-label="Ancho" /></Campo><Campo label="Alto" valor={PIEZA.alto}><Slider defaultValue={[49]} aria-label="Alto" /></Campo></div>
                <div className="flex flex-col gap-3"><Campo label="Formato"><Seg opciones={["R-9", "R-12"]} valor="R-12" /></Campo><Campo label="Patrón"><Seg opciones={["Espiral", "Franjas", "Liso"]} valor="Espiral" /></Campo></div>
                <div className="flex flex-col gap-3"><Campo label="Lugar"><Seg opciones={["Piso", "Pared", "Techo"]} valor="Piso" /></Campo><div className="flex gap-1"><Button size="sm" variant="ghost"><Paintbrush />Pintar</Button><Button size="sm" variant="ghost"><Copy />Duplicar</Button><Button size="icon-sm" variant="ghost" aria-label="Más acciones"><MoreHorizontal /></Button></div></div>
              </Editor>
            )}
            {estado !== "escena" && (
              <>
                <Fila nivel={1} nombre="Cuartetos 1–13" medidas="tramo izquierdo" globos={52} colores={["970", "080", "970", "005"]} abierta={false} />
                <Fila nivel={1} nombre={CUARTETO.nombre} medidas={CUARTETO.posicion} globos={4} colores={CUARTETO.globos} abierta={estado === "modulo"} />
                {estado === "modulo" && CUARTETO.globos.map((c, i) => (
                  <React.Fragment key={i}>
                    <Fila nivel={2} nombre={<span className="inline-flex items-center gap-2"><Muestra codigo={c} size={12} />Globo {i + 1} · {COLORES[c].nombre}</span>} medidas="R-12 · 25 cm" globos={1} elegida={i + 1 === GLOBO_ELEGIDO} />
                    {i + 1 === GLOBO_ELEGIDO && (
                      <Editor>
                        <div className="flex flex-col gap-2"><span className="text-[13px] text-muted-foreground">Color del globo {GLOBO_ELEGIDO}</span><div className="flex gap-2">{(["970", "080", "005"] as Codigo[]).map((k) => <button key={k} type="button" role="radio" aria-checked={k === "080"} aria-label={COLORES[k].nombre} className="rounded-full p-0.5"><Muestra codigo={k} size={26} elegida={k === "080"} /></button>)}</div></div>
                        <div className="col-span-2 flex flex-col gap-2"><span className="text-[13px] text-muted-foreground">Aplicar el cambio a</span><Seg opciones={["Este globo", "Este cuarteto", "Cada 2", "Todos"]} valor="Este globo" /><span className="text-xs text-muted-foreground">«Todos» cambia el globo 2 en los 28 cuartetos.</span></div>
                      </Editor>
                    )}
                  </React.Fragment>
                ))}
                <Fila nivel={1} nombre="Cuartetos 15–28" medidas="tramo derecho" globos={56} colores={["970", "080", "970", "005"]} abierta={false} />
              </>
            )}
          </>
        )}
        {estado === "forma" && (
          <>
            <Fila nivel={0} nombre={<span className="inline-flex items-center gap-2"><img src={imgArcoClasico} alt="" className="size-6 rounded object-cover" />Arco clásico <span className="text-xs font-normal text-muted-foreground">· borrador</span></span>} medidas="2,6 × 2,45 m" lugar="Piso" globos={112} colores={["970", "080", "005"]} elegida borrador />
            <Editor>
              <div className="flex flex-col gap-3"><Campo label="Ancho entre patas" valor="2,6 m"><Slider defaultValue={[52]} aria-label="Ancho entre patas" /></Campo><Campo label="Alto" valor="2,45 m"><Slider defaultValue={[49]} aria-label="Alto" /></Campo></div>
              <div className="flex flex-col gap-3"><Campo label="Formato"><Seg opciones={["R-9", "R-12"]} valor="R-12" /></Campo><p className="text-[13px]"><b className="font-mono font-medium">28</b> cuartetos · <b className="font-mono font-medium">112</b> globos</p></div>
              <div className="flex flex-col justify-end gap-2"><Button><Plus />Crear arco</Button><Button variant="ghost">Descartar borrador</Button></div>
            </Editor>
          </>
        )}
      </TableBody>
    </Table>
  );
}

function PieLista({ estado }: { estado: Estado }) {
  const vacia = estado === "vacia" || estado === "forma";
  return (
    <section aria-label="Lista de compra" className="border-t border-border bg-card px-4 py-3">
      <div className="mb-1.5 flex items-center justify-between">
        <h2 className="text-sm font-semibold">Lista de compra {vacia ? "" : `· ${ESCENA.globos} globos`}</h2>
        <div className="flex gap-1"><Button size="sm" variant="ghost"><Copy />Copiar</Button><Button size="sm" variant="ghost"><FileText />Hoja de armado</Button><Button size="sm" variant="ghost">Productos de tienda</Button></div>
      </div>
      {vacia ? <p className="text-[13px] text-muted-foreground">{estado === "forma" ? "El borrador cuenta 112 globos; entran a la lista al crearlo." : "La escena no lleva globos todavía."}</p> : (
        <ul className="grid grid-cols-3 gap-x-4">{LISTA.map((l) => <li key={l.codigo} className="flex items-center justify-between gap-2 py-1 text-[13px]"><span className="min-w-0 truncate"><NombreColor codigo={l.codigo} formato={l.formato} /></span><span className="font-mono tabular-nums">{l.cantidad}</span></li>)}</ul>
      )}
    </section>
  );
}

function Documento({ estado }: { estado: Estado }) {
  return (
    <div className="flex h-full min-h-0 flex-col bg-card">
      <div className="flex items-center gap-2 border-b border-border px-4 py-2.5">
        <Button size="sm"><Plus />Crear forma</Button>
        <Button size="sm" variant="outline">Añadir del catálogo…</Button>
        <Button size="sm" variant="ghost">Ideas</Button>
        <div className="flex-1" />
        <Button size="sm" variant="ghost"><SunMedium />Sala</Button>
      </div>
      <div className="border-b border-border px-4 py-2.5"><PedirIA compacta alcance={estado === "modulo" ? `Globo ${GLOBO_ELEGIDO} de ${CUARTETO.nombre}` : estado === "pieza" ? PIEZA.nombre : "Escena entera"} /></div>
      <div className="min-h-0 flex-1 overflow-y-auto px-2"><AnimatePresence initial={false}><Hoja estado={estado} /></AnimatePresence>
        {estado === "vacia" && <p className="px-3 py-6 text-sm text-muted-foreground">La sala está vacía: «Crear forma» añade un borrador aquí y su boceto en el visor.</p>}
      </div>
      <PieLista estado={estado} />
    </div>
  );
}

function VisorD({ estado, tablet }: { estado: Estado; tablet: boolean }) {
  return (
    <Visor estado={estado}>
      <div className="absolute inset-x-0 top-3 flex justify-center"><HerramientasVisor compacta={tablet} /></div>
      <div className="absolute bottom-3 right-3"><Button variant="outline" className="bg-card"><Camera />Foto realista</Button></div>
    </Visor>
  );
}

function App() {
  const { estado, tablet } = useEstado();
  return (
    <Marco tablet={tablet} nota="D · Hoja de armado viva">
      <div className="flex h-full flex-col">
        {tablet ? <><PestanasApp tablet /><BarraEscena tablet /></> : <div className="flex"><PestanasApp tablet={false} /><BarraEscena tablet={false} /></div>}
        {tablet ? (
          <><div className="h-[470px] shrink-0"><VisorD estado={estado} tablet /></div><div className="min-h-0 flex-1 border-t border-border"><Documento estado={estado} /></div></>
        ) : (
          <div className="flex min-h-0 flex-1"><aside aria-label="Hoja de la decoración" className="w-[660px] shrink-0 border-r border-border"><Documento estado={estado} /></aside><main className="min-w-0 flex-1"><VisorD estado={estado} tablet={false} /></main></div>
        )}
      </div>
    </Marco>
  );
}

mountMockup(App, { title: "Taller 3D · D · Hoja de armado viva", views: VISTAS, states: ESTADOS });
