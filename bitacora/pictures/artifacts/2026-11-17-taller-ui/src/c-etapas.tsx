// Proposal C — «Por etapas»: the work is organised the way a decorator plans an event: 1 Sala, 2 Estructuras,
// 3 Detalles y colores, 4 Revisar y comprar. A stepper under the scene bar chooses the stage; each stage brings its own left
// panel (what you pick from) and right panel (what you adjust). Stages never lock: you can jump to any of them.
// Mock-state mapping: «Escena vacía» → 1, «Crear forma guiada» and «Estructura elegida» → 2, «Módulo» → 3, «Escena» → 4.
import { AnimatePresence, motion } from "motion/react";
import { ArrowRight, Camera, Check, Copy, Download, FileText, Paintbrush, Plus, Save, SunMedium } from "lucide-react";
import { Button } from "@bitacora/ui/components/ui/button";
import { Slider } from "@bitacora/ui/components/ui/slider";
import { Switch } from "@bitacora/ui/components/ui/switch";
import { mountMockup } from "@kit/mockup";
import { Avatar, ContadorVisor, ESCENA, ESTADOS, FilasLista, HerramientasVisor, Marco, Migas, PestanasApp, PIEZA, VISTAS, Visor, useEstado, type Estado } from "./comun";
import {
  ArbolEscena, BotonAyuda, BuscarCatalogo, Campo, DeshacerRehacer, EstadoGuardado, FormaGuiada, NombreEscena, OrigenesAnadir, PedirIA,
  PropiedadesModulo, PropiedadesPieza, Seccion, TarjetasCatalogo,
} from "./paneles";

const ETAPAS = ["Sala", "Estructuras", "Detalles y colores", "Revisar y comprar"] as const;
const etapaDe = (e: Estado) => (e === "vacia" ? 0 : e === "forma" || e === "pieza" ? 1 : e === "modulo" ? 2 : 3);
const deslizar = { type: "spring" as const, stiffness: 300, damping: 32 }; // this direction travels sideways between stages

function BarraEscena({ tablet }: { tablet: boolean }) {
  return (
    <header className="flex h-12 min-w-0 flex-1 items-center gap-2 border-b border-border bg-card px-3">
      <NombreEscena compacta={tablet} />{!tablet && <EstadoGuardado />}
      <span aria-hidden className="mx-1 h-5 w-px bg-border" /><DeshacerRehacer />
      <div className="flex-1" />
      <span className="text-xs text-muted-foreground"><b className="font-mono font-medium text-foreground">112</b> globos</span>
      {!tablet && <BotonAyuda />}<Avatar />
    </header>
  );
}

function Etapas({ actual }: { actual: number }) {
  return (
    <nav aria-label="Etapas de la decoración" className="flex h-[52px] shrink-0 items-stretch border-b border-border bg-card px-3">
      <ol className="flex flex-1">
        {ETAPAS.map((e, i) => (
          <li key={e} className="relative flex flex-1">
            <button type="button" aria-current={i === actual ? "step" : undefined} className={`flex flex-1 items-center gap-2.5 px-3 text-left ${i === actual ? "text-foreground" : "text-muted-foreground hover:text-foreground"}`}>
              <span className={`grid size-6 shrink-0 place-items-center rounded-full border text-xs font-semibold ${i < actual ? "border-foreground bg-foreground text-background" : i === actual ? "border-foreground" : "border-border"}`}>{i < actual ? <Check className="size-3.5" aria-hidden /> : i + 1}</span>
              <span className="truncate text-sm font-medium">{e}</span>
            </button>
            {i === actual && <motion.span layoutId="etapa" transition={deslizar} className="absolute inset-x-3 bottom-0 h-0.5 bg-foreground" />}
          </li>
        ))}
      </ol>
    </nav>
  );
}

function Siguiente({ actual }: { actual: number }) {
  if (actual >= 3) return null;
  return <div className="border-t border-border p-3"><Button variant="outline" className="w-full justify-between">Siguiente: {ETAPAS[actual + 1]}<ArrowRight /></Button></div>;
}

/** Left: what you pick from in this stage. */
function Izquierda({ estado }: { estado: Estado }) {
  const etapa = etapaDe(estado);
  if (etapa === 0) return (
    <>
      <Seccion titulo="Medidas de la sala">
        <Campo label="Ancho" valor="6 m"><Slider defaultValue={[50]} aria-label="Ancho de la sala" /></Campo>
        <Campo label="Fondo" valor="5 m"><Slider defaultValue={[42]} aria-label="Fondo de la sala" /></Campo>
        <Campo label="Alto (al techo)" valor="3,2 m"><Slider defaultValue={[40]} aria-label="Alto de la sala" /></Campo>
      </Seccion>
      <Seccion titulo="Superficies">
        {["Piso", "Pared del fondo", "Paredes laterales", "Techo"].map((s) => <label key={s} className="flex items-center justify-between text-[13px]">{s}<Switch defaultChecked aria-label={s} /></label>)}
      </Seccion>
    </>
  );
  if (etapa === 1) return (
    <div className="flex flex-col gap-3 p-3">
      <BuscarCatalogo placeholder="Buscar estructura: arco, columna…" />
      <p className="text-xs text-muted-foreground">Elige una forma: se dibuja como boceto en la sala y ajustas sus medidas antes de crearla.</p>
      <TarjetasCatalogo columnas={2} />
      <h3 className="pt-1 text-xs font-semibold text-muted-foreground">Ideas completas</h3>
      <TarjetasCatalogo columnas={2} ideas tam="sm" />
      <OrigenesAnadir />
    </div>
  );
  if (etapa === 2) return (
    <>
      <div className="p-2"><ArbolEscena estado={estado} /></div>
      <Seccion titulo="Colgar decoraciones" accion={<Button size="sm" variant="ghost">Ver todas</Button>}>
        <p className="text-xs text-muted-foreground">Flores, racimos y utilería para el arco: arrástralas a un ancla.</p>
        <TarjetasCatalogo columnas={2} ideas tam="sm" />
      </Seccion>
    </>
  );
  return (
    <>
      <Seccion titulo="Lista de compra" accion={<Button size="sm" variant="ghost"><Copy />Copiar</Button>}><FilasLista /></Seccion>
      <Seccion titulo="Por pieza"><p className="flex justify-between text-[13px]"><span>{PIEZA.nombre}</span><span className="font-mono">112</span></p></Seccion>
      <Seccion titulo="Productos exactos de la tienda"><p className="text-[13px] text-muted-foreground">Calculando los productos exactos de la tienda…</p></Seccion>
      <div className="p-3"><Button variant="outline" className="w-full"><FileText />Hoja de armado</Button></div>
    </>
  );
}

/** Right: what you adjust in this stage. */
function Derecha({ estado }: { estado: Estado }) {
  const etapa = etapaDe(estado);
  if (etapa === 0) return (
    <Seccion titulo="Ambiente de la sala">
      <p className="text-xs text-muted-foreground">Un clic pone piso, paredes, techo, cielo y luces.</p>
      <div className="grid grid-cols-2 gap-2">{["Salón claro", "Jardín", "Terraza", "Estudio"].map((a, i) => <button key={a} type="button" aria-pressed={i === 0} className={`h-14 rounded-md border text-[13px] ${i === 0 ? "border-foreground" : "border-border"}`}>{a}</button>)}</div>
      <Campo label="Luces colocadas"><p className="text-[13px] text-muted-foreground">Todavía no hay luces colocadas.</p></Campo>
      <Button size="sm" variant="outline" className="w-fit"><SunMedium />Luz y lente del visor</Button>
    </Seccion>
  );
  if (estado === "forma") return (
    <>
      <FormaGuiada paso={2} />
      <div className="mt-auto flex gap-2 border-t border-border p-3"><Button variant="ghost" className="flex-1">Cancelar</Button><Button className="flex-1"><Plus />Crear arco</Button></div>
    </>
  );
  if (etapa === 1) return <><div className="flex gap-1 border-b border-border px-3 py-2"><Button size="sm" variant="ghost"><Copy />Duplicar</Button><Button size="sm" variant="ghost">Colgar decoración</Button></div><PropiedadesPieza denso={false} /></>;
  if (etapa === 2) return <><div className="flex gap-1 border-b border-border px-3 py-2"><Button size="sm" variant="ghost"><Paintbrush />Pintar a mano</Button><Button size="sm" variant="ghost">Colores de la escena</Button></div><PropiedadesModulo /></>;
  return (
    <>
      <Seccion titulo="Foto realista">
        <p className="text-xs text-muted-foreground">Convierte lo que se ve en el visor en una foto realista con IA (gíralo antes para elegir el ángulo).</p>
        <Button><Camera />Generar foto realista</Button>
        <p className="text-xs text-muted-foreground">Tus fotos (0)</p>
      </Seccion>
      <Seccion titulo="Entregar">
        <Button variant="outline" className="justify-start"><Download />Descargar PNG · 3000 px</Button>
        <Button variant="outline" className="justify-start"><Download />Descargar modelo GLB</Button>
        <Button variant="outline" className="justify-start"><Save />Guardar proyecto</Button>
        <Button variant="outline" className="justify-start">Guardar la escena en mi biblioteca…</Button>
      </Seccion>
    </>
  );
}

function VisorEtapa({ estado, tablet }: { estado: Estado; tablet: boolean }) {
  return (
    <div className="flex h-full flex-col">
      <div className="relative min-h-0 flex-1">
        <Visor estado={estado}>
          {estado !== "forma" && estado !== "vacia" && <div className="absolute left-3 top-3 rounded-md border border-border bg-card px-2.5 py-1 shadow-sm"><Migas estado={estado} compacta /></div>}
          <div className={`absolute ${tablet ? "right-3 top-3" : "inset-x-0 bottom-3 flex justify-center"}`}><HerramientasVisor vertical={tablet} compacta={tablet} /></div>
          {!tablet && estado !== "vacia" && estado !== "forma" && <div className="absolute bottom-3 left-3"><ContadorVisor /></div>}
        </Visor>
      </div>
      <div className="border-t border-border bg-card px-3 py-2"><PedirIA compacta alcance={estado === "modulo" ? "Cuarteto 14" : estado === "pieza" ? PIEZA.nombre : "Escena entera"} /></div>
    </div>
  );
}

function App() {
  const { estado, tablet } = useEstado();
  const etapa = etapaDe(estado);
  const panelIzq = (
    <AnimatePresence mode="wait" initial={false}>
      <motion.div key={etapa} initial={{ x: -24, opacity: 0 }} animate={{ x: 0, opacity: 1 }} exit={{ x: 24, opacity: 0 }} transition={deslizar} className="min-h-0 flex-1 overflow-y-auto">
        <Izquierda estado={estado} />
      </motion.div>
    </AnimatePresence>
  );
  const panelDer = <div className="flex min-h-0 flex-1 flex-col overflow-y-auto"><Derecha estado={estado} /></div>;
  const titulo = <div className="border-b border-border px-4 py-3"><h2 className="text-base font-semibold">{ETAPAS[etapa]}</h2><p className="text-xs text-muted-foreground">{["Medidas, superficies y ambiente", "Formas grandes: arcos, columnas, aros", "Módulos, globos, pintura y decoraciones colgadas", `${ESCENA.globos} globos · lista, fotos y entrega`][etapa]}</p></div>;
  return (
    <Marco tablet={tablet} nota="C · Por etapas">
      <div className="flex h-full flex-col">
        {tablet ? <><PestanasApp tablet /><BarraEscena tablet /></> : <div className="flex"><PestanasApp tablet={false} /><BarraEscena tablet={false} /></div>}
        <Etapas actual={etapa} />
        {tablet ? (
          <>
            <div className="h-[540px] shrink-0"><VisorEtapa estado={estado} tablet /></div>
            <div className="flex min-h-0 flex-1 border-t border-border">
              <aside aria-label={`${ETAPAS[etapa]}: elegir`} className="flex w-[380px] shrink-0 flex-col border-r border-border">{titulo}{panelIzq}</aside>
              <aside aria-label={`${ETAPAS[etapa]}: ajustar`} className="flex min-w-0 flex-1 flex-col">{panelDer}<Siguiente actual={etapa} /></aside>
            </div>
          </>
        ) : (
          <div className="flex min-h-0 flex-1">
            <aside aria-label={`${ETAPAS[etapa]}: elegir`} className="flex w-[312px] shrink-0 flex-col border-r border-border bg-card">{titulo}{panelIzq}</aside>
            <main className="min-w-0 flex-1"><VisorEtapa estado={estado} tablet={false} /></main>
            <aside aria-label={`${ETAPAS[etapa]}: ajustar`} className="flex w-[328px] shrink-0 flex-col border-l border-border bg-card">{panelDer}<Siguiente actual={etapa} /></aside>
          </div>
        )}
      </div>
    </Marco>
  );
}

mountMockup(App, { title: "Taller 3D · C · Por etapas", views: VISTAS, states: ESTADOS });
