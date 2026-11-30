// Panels shared by the four proposals: catalogue, properties (structure / module / balloon), guided shape flow,
// AI request, scene-level controls and the scene outline. Mock data comes from comun.tsx.
import * as React from "react";
import { Box, Camera, ChevronDown, ChevronRight, CircleHelp, Download, Eye, EyeOff, House, Layers, Plus, Redo2, Search, ShoppingCart, Sparkles, Undo2 } from "lucide-react";
import { Button } from "@bitacora/ui/components/ui/button";
import { Input } from "@bitacora/ui/components/ui/input";
import { Slider } from "@bitacora/ui/components/ui/slider";
import { Skeleton } from "@bitacora/ui/components/ui/skeleton";
import { COLORES, CUARTETO, ESCENA, FORMAS, GLOBO_ELEGIDO, IDEAS, Muestra, NombreColor, PIEZA, imgArcoClasico, type Codigo, type Estado } from "./comun";

// ------------------------------------------------------------------------------------------------------- panels: add

/** Catalogue cards of the current «Añadir» panel, with the real renders and Sempertex reference photos. */
export function TarjetasCatalogo({ columnas = 2, ideas = false, tam = "md" }: { columnas?: number; ideas?: boolean; tam?: "sm" | "md" }) {
  const items = ideas ? IDEAS.map((i) => ({ id: i.nombre, nombre: i.nombre, detalle: "Idea de sempertex.com", img: i.img })) : FORMAS.slice(0, 4);
  return (
    <ul className="grid gap-2" style={{ gridTemplateColumns: `repeat(${columnas}, minmax(0, 1fr))` }}>
      {items.map((f) => (
        <li key={f.id + f.detalle}>
          <button type="button" className="group flex w-full flex-col gap-1.5 rounded-lg border border-border bg-card p-1.5 text-left hover:border-foreground/40 focus-visible:outline-2 focus-visible:outline-ring">
            <span className={`block w-full overflow-hidden rounded-md bg-muted ${tam === "sm" ? "h-16" : "h-[84px]"}`}><img src={f.img} alt="" className="h-full w-full object-cover transition-transform duration-200 group-hover:scale-[1.03]" /></span>
            <span className="px-0.5 text-[13px] font-medium leading-tight">{f.nombre}</span>
            <span className="px-0.5 text-xs leading-tight text-muted-foreground">{f.detalle}</span>
          </button>
        </li>
      ))}
    </ul>
  );
}

export function BuscarCatalogo({ placeholder = "Buscar: columna, flor, dorado…" }: { placeholder?: string }) {
  return (
    <div className="relative">
      <Search aria-hidden className="pointer-events-none absolute left-2.5 top-1/2 size-4 -translate-y-1/2 text-muted-foreground" />
      <Input aria-label="Buscar en el catálogo" placeholder={placeholder} className="h-9 pl-8" />
    </div>
  );
}

/** Rest of «Añadir» kept as entry points: new adjustable pieces, loose balloons, your library, search by photo, filters. */
export function OrigenesAnadir() {
  const filas = ["Nuevas · ajustables", "Globos sueltos", "De tu biblioteca", "Buscar por foto", "Celebración y temática"];
  return (
    <ul className="flex flex-col">
      {filas.map((f) => (
        <li key={f}><button type="button" className="flex h-9 w-full items-center justify-between rounded-md px-2 text-left text-[13px] hover:bg-muted">{f}<ChevronRight aria-hidden className="size-4 text-muted-foreground" /></button></li>
      ))}
    </ul>
  );
}

// ----------------------------------------------------------------------------------------------- panels: properties

export function Campo({ label, children, valor }: { label: string; children?: React.ReactNode; valor?: string }) {
  return (
    <div className="flex flex-col gap-1.5">
      <div className="flex items-baseline justify-between text-[13px]"><span className="text-muted-foreground">{label}</span>{valor && <span className="font-mono tabular-nums">{valor}</span>}</div>
      {children}
    </div>
  );
}
export function Seccion({ titulo, children, accion }: { titulo: string; children: React.ReactNode; accion?: React.ReactNode }) {
  return (
    <section className="flex flex-col gap-3 border-b border-border px-4 py-4 last:border-b-0">
      <div className="flex items-center justify-between"><h3 className="text-[13px] font-semibold">{titulo}</h3>{accion}</div>
      {children}
    </section>
  );
}
function Segmentos({ opciones, valor }: { opciones: string[]; valor: string }) {
  const [v, setV] = React.useState(valor);
  return (
    <div role="radiogroup" className="grid gap-1 rounded-lg bg-muted p-[3px]" style={{ gridTemplateColumns: `repeat(${opciones.length}, minmax(0,1fr))` }}>
      {opciones.map((o) => (
        <button key={o} type="button" role="radio" aria-checked={v === o} onClick={() => setV(o)}
          className={`h-7 rounded-md text-xs font-medium ${v === o ? "bg-card text-foreground shadow-sm" : "text-muted-foreground hover:text-foreground"}`}>{o}</button>
      ))}
    </div>
  );
}
function ColoresEnOrden() {
  return (
    <div className="flex flex-col gap-1.5">
      {(["970", "080", "970", "005"] as Codigo[]).map((c, i) => (
        <button key={i} type="button" className="flex h-9 items-center gap-2 rounded-md border border-border px-2 text-left text-[13px] hover:bg-muted">
          <span className="w-4 font-mono text-xs text-muted-foreground">{i + 1}</span><NombreColor codigo={c} /><ChevronDown aria-hidden className="ml-auto size-4 text-muted-foreground" />
        </button>
      ))}
    </div>
  );
}

/** The structure's properties: what the Inspector and «Editar sola» split today, in one place. */
export function PropiedadesPieza({ denso = false }: { denso?: boolean }) {
  return (
    <>
      <Seccion titulo="Medidas">
        <Campo label="Ancho" valor={PIEZA.ancho}><Slider defaultValue={[52]} aria-label="Ancho" /></Campo>
        <Campo label="Alto" valor={PIEZA.alto}><Slider defaultValue={[49]} aria-label="Alto" /></Campo>
      </Seccion>
      <Seccion titulo="Globos y patrón">
        <div className="grid grid-cols-2 gap-2">
          <Campo label="Formato"><Segmentos opciones={["R-9", "R-12"]} valor="R-12" /></Campo>
          <Campo label="Inflado" valor={PIEZA.inflado} />
        </div>
        <Campo label="Patrón"><Segmentos opciones={["Espiral", "Franjas", "Liso"]} valor="Espiral" /></Campo>
        {!denso && <Campo label="Colores en orden"><ColoresEnOrden /></Campo>}
      </Seccion>
      <Seccion titulo="Lugar">
        <Campo label="Dónde va"><Segmentos opciones={["Piso", "Pared", "Techo", "Suelta"]} valor="Piso" /></Campo>
        <p className="text-xs text-muted-foreground">En el piso · arrástrala en el visor o usa las flechas.</p>
      </Seccion>
      {!denso && (
        <Seccion titulo="Decoraciones colgadas" accion={<Button size="sm" variant="ghost"><Plus />Colgar una</Button>}>
          <p className="text-[13px] text-muted-foreground">Nada colgado todavía.</p>
        </Seccion>
      )}
    </>
  );
}

/** The new module level: the quartet, its four balloons and the scope of a colour change. */
export function PropiedadesModulo({ compacta = false }: { compacta?: boolean }) {
  return (
    <>
      <Seccion titulo={`${CUARTETO.nombre} · ${CUARTETO.posicion}`}>
        <div className="flex items-center gap-3">
          <div className="grid grid-cols-2 gap-1 rounded-lg bg-muted p-2">
            {CUARTETO.globos.map((c, i) => <Muestra key={i} codigo={c} size={compacta ? 22 : 26} elegida={i + 1 === GLOBO_ELEGIDO} />)}
          </div>
          <p className="text-xs leading-snug text-muted-foreground">4 globos R-12. Toca uno en el visor o aquí para cambiar solo ese.</p>
        </div>
      </Seccion>
      <Seccion titulo={`Globo ${GLOBO_ELEGIDO}`}>
        <div className="flex items-center justify-between text-[13px]"><NombreColor codigo="080" formato="R-12" /><span className="text-xs text-muted-foreground">25 cm</span></div>
        <div className="flex flex-wrap gap-2" role="radiogroup" aria-label="Color del globo">
          {(["970", "080", "005"] as Codigo[]).map((c) => (
            <button key={c} type="button" role="radio" aria-checked={c === "080"} aria-label={`${c} ${COLORES[c].nombre}`} className="rounded-full p-0.5"><Muestra codigo={c} size={28} elegida={c === "080"} /></button>
          ))}
          <Button size="sm" variant="outline" className="h-8">Otro color…</Button>
        </div>
      </Seccion>
      <Seccion titulo="Aplicar el cambio a">
        <Segmentos opciones={["Este globo", "Este cuarteto", "Cada 2", "Todos"]} valor="Este globo" />
        <p className="text-xs text-muted-foreground">«Todos» cambia el globo 2 en los 28 cuartetos.</p>
      </Seccion>
    </>
  );
}

/** Guided shape flow: pick → ghost → measures → create. `paso` 1 lists the shapes, 2 shows the measures. */
export function FormaGuiada({ paso = 2, columnas = 2 }: { paso?: 1 | 2; columnas?: number }) {
  return (
    <div className="flex flex-col">
      <ol className="flex gap-1 px-4 pt-4 text-xs" aria-label="Pasos">
        {["Forma", "Medidas", "Globos"].map((p, i) => (
          <li key={p} className={`flex flex-1 flex-col gap-1 ${i + 1 <= paso ? "text-foreground" : "text-muted-foreground"}`}>
            <span className={`h-1 rounded-full ${i + 1 <= paso ? "bg-foreground" : "bg-muted"}`} /><span>{i + 1}. {p}</span>
          </li>
        ))}
      </ol>
      {paso === 1 ? (
        <div className="p-4"><TarjetasCatalogo columnas={columnas} /></div>
      ) : (
        <>
          <div className="flex items-center gap-3 px-4 pt-4">
            <img src={imgArcoClasico} alt="" className="size-12 rounded-md object-cover" />
            <div className="min-w-0 flex-1"><p className="text-sm font-medium">Arco clásico</p><p className="text-xs text-muted-foreground">Cuartetos en espiral</p></div>
            <Button size="sm" variant="ghost">Cambiar</Button>
          </div>
          <Seccion titulo="Medidas">
            <Campo label="Ancho entre patas" valor="2,6 m"><Slider defaultValue={[52]} aria-label="Ancho entre patas" /></Campo>
            <Campo label="Alto" valor="2,45 m"><Slider defaultValue={[49]} aria-label="Alto" /></Campo>
            <p className="text-xs text-muted-foreground">El boceto del visor sigue a las medidas; nada se arma hasta «Crear».</p>
          </Seccion>
          <Seccion titulo="Globos">
            <Campo label="Formato"><Segmentos opciones={["R-9", "R-12"]} valor="R-12" /></Campo>
            <div className="flex items-center justify-between text-[13px]"><span className="text-muted-foreground">Resultado</span><span><b className="font-mono font-medium">28</b> cuartetos · <b className="font-mono font-medium">112</b> globos</span></div>
          </Seccion>
        </>
      )}
    </div>
  );
}

/** The AI request box (scope chip + prompt), as in ComposicionIA. */
export function PedirIA({ alcance = "Escena entera", compacta = false }: { alcance?: string; compacta?: boolean }) {
  return (
    <div className="flex flex-col gap-2">
      <div className="flex items-center gap-2 text-xs text-muted-foreground"><Sparkles aria-hidden className="size-3.5" />La IA cambiará: <span className="rounded-md border border-border px-1.5 py-0.5 text-foreground">{alcance}</span></div>
      <div className="flex items-end gap-2 rounded-lg border border-border bg-card p-2">
        <textarea rows={compacta ? 1 : 2} aria-label="Qué quieres cambiar en la escena" placeholder="Pídele un cambio… «copia esta columna al otro lado»" className="min-h-0 flex-1 resize-none bg-transparent text-[13px] outline-none placeholder:text-muted-foreground" />
        <Button size="icon" variant="ghost" aria-label="Adjuntar una foto de la decoración"><Camera /></Button>
        <Button size="sm" variant="outline">Enviar</Button>
      </div>
    </div>
  );
}

export function EscenaVacia({ onAnadir }: { onAnadir?: () => void }) {
  return (
    <div className="flex flex-col items-center gap-3 px-6 py-8 text-center">
      <Box aria-hidden className="size-6 text-muted-foreground" />
      <p className="max-w-64 text-sm">La sala está vacía: añade una pieza o crea una forma guiada.</p>
      <div className="flex gap-2"><Button size="sm" onClick={onAnadir}><Plus />Crear forma</Button><Button size="sm" variant="outline">Ver ideas</Button></div>
    </div>
  );
}

export function CargandoLista() {
  return <div className="flex flex-col gap-2 p-4"><Skeleton className="h-4 w-2/3" /><Skeleton className="h-4 w-1/2" /><Skeleton className="h-4 w-3/5" /></div>;
}

// --------------------------------------------------------------------------------------------- scene-level controls

export function NombreEscena({ compacta = false }: { compacta?: boolean }) {
  return (
    <button type="button" className="flex min-w-0 items-center gap-1 rounded-md px-1.5 py-1 hover:bg-muted" aria-haspopup="menu" aria-label={`Escena: ${ESCENA.nombre}. Opciones de la escena`}>
      <span className={`truncate font-semibold ${compacta ? "text-[13px]" : "text-sm"}`}>{ESCENA.nombre}</span><ChevronDown aria-hidden className="size-4 text-muted-foreground" />
    </button>
  );
}
export function EstadoGuardado() {
  return <span className="whitespace-nowrap text-xs text-muted-foreground">Guardado hace 1 min</span>;
}
export function DeshacerRehacer() {
  return (
    <div className="flex gap-0.5">
      <Button size="icon" variant="ghost" aria-label="Deshacer (Ctrl+Z)" title="Deshacer (Ctrl+Z)"><Undo2 /></Button>
      <Button size="icon" variant="ghost" aria-label="Rehacer (Ctrl+Y)" title="Rehacer (Ctrl+Y)"><Redo2 /></Button>
    </div>
  );
}
export function BotonFoto({ solo = false }: { solo?: boolean }) {
  return <Button variant="outline" size={solo ? "icon" : "default"} aria-label="Foto realista" title="Foto realista"><Camera />{!solo && "Foto realista"}</Button>;
}
export function BotonExportar() {
  return <Button variant="ghost" size="icon" aria-label="Exportar: PNG 3000 px o modelo GLB" title="Exportar (PNG 3000 px · GLB)"><Download /></Button>;
}
export function BotonLista({ primaria = true, corto = false }: { primaria?: boolean; corto?: boolean }) {
  return (
    <Button variant={primaria ? "default" : "outline"} aria-label={`Lista de compra: ${ESCENA.globos} globos`}>
      <ShoppingCart />{!corto && <span>Lista de compra ·</span>}<span className="font-mono">{ESCENA.globos}</span>
    </Button>
  );
}
export function BotonAyuda() {
  return <Button variant="ghost" size="icon" aria-label="Ayuda y atajos de teclado" title="Ayuda y atajos"><CircleHelp /></Button>;
}

/** A row of the scene outline (structure, module or balloon) with show/hide. */
export function FilaArbol({ nivel, nombre, detalle, elegida = false, abierta, oculta = false, icono }: { nivel: number; nombre: string; detalle?: string; elegida?: boolean; abierta?: boolean; oculta?: boolean; icono?: React.ReactNode }) {
  return (
    <li>
      <div className={`group flex h-8 items-center gap-1.5 rounded-md pr-1 text-[13px] ${elegida ? "bg-secondary font-medium text-foreground" : "text-foreground/85 hover:bg-muted"}`} style={{ paddingLeft: 6 + nivel * 14 }}>
        <span className="grid size-4 place-items-center text-muted-foreground">{abierta === undefined ? null : abierta ? <ChevronDown className="size-3.5" aria-hidden /> : <ChevronRight className="size-3.5" aria-hidden />}</span>
        {icono}
        <button type="button" className="min-w-0 flex-1 truncate text-left" aria-current={elegida || undefined}>{nombre}</button>
        {detalle && <span className="font-mono text-xs text-muted-foreground tabular-nums">{detalle}</span>}
        <button type="button" aria-label={oculta ? `Mostrar ${nombre}` : `Ocultar ${nombre}`} className="grid size-6 place-items-center rounded text-muted-foreground opacity-0 hover:bg-card group-hover:opacity-100 focus-visible:opacity-100">
          {oculta ? <EyeOff className="size-3.5" aria-hidden /> : <Eye className="size-3.5" aria-hidden />}
        </button>
      </div>
    </li>
  );
}

/** Scene > structure > modules > balloons, opened down to the current selection. */
export function ArbolEscena({ estado }: { estado: Estado }) {
  if (estado === "vacia" || estado === "forma") {
    return <ul className="flex flex-col"><FilaArbol nivel={0} nombre="Sala" detalle="6 × 5 m" icono={<House className="size-3.5 text-muted-foreground" aria-hidden />} /></ul>;
  }
  const abierto = estado === "modulo";
  return (
    <ul className="flex flex-col" aria-label="Piezas de la escena">
      <FilaArbol nivel={0} nombre="Sala" detalle="6 × 5 m" icono={<House className="size-3.5 text-muted-foreground" aria-hidden />} />
      <FilaArbol nivel={0} nombre={PIEZA.nombre} detalle="112" abierta={abierto || estado === "pieza"} elegida={estado === "pieza"} icono={<Layers className="size-3.5 text-muted-foreground" aria-hidden />} />
      {(abierto || estado === "pieza") && (
        <>
          <FilaArbol nivel={1} nombre="Cuartetos 1–13" detalle="52" abierta={false} />
          <FilaArbol nivel={1} nombre={CUARTETO.nombre} detalle="4" abierta={abierto} elegida={false} />
          {abierto && CUARTETO.globos.map((c, i) => (
            <FilaArbol key={i} nivel={2} nombre={`Globo ${i + 1} · ${COLORES[c].nombre}`} elegida={i + 1 === GLOBO_ELEGIDO} icono={<Muestra codigo={c} size={12} />} />
          ))}
          <FilaArbol nivel={1} nombre="Cuartetos 15–28" detalle="56" abierta={false} />
        </>
      )}
    </ul>
  );
}
