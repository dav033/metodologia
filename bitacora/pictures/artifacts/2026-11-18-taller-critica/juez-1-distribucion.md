# Juez 1 · Distribución espacial y jerarquía visual del Taller 3D

Revisión de solo lectura de `main` (4bb4461a9 + e43c65f8a). Evidencia: `01-vacia.png` (app actual, escena vacía),
`dueno-1/2/4` (build un poco anterior) y el código citado. No ejecuté la app; lo que depende de un estado que no aparece
en las capturas (estructura o módulo elegido en el build actual) se deduce del código y va marcado **(código)**.

> **Corrección de escala.** El encargo habla de un DPR de ~1,46 (~2570 px CSS). La captura dice otra cosa: la barra
> superior, que mide `h-12` = 48 px CSS, ocupa 48 px físicos (33 px en la miniatura × 1,456), y los botones `h-9` de la
> columna del dock miden 36 px físicos. El navegador estaba a **escala efectiva 1:1**: la app se maquetó para
> **~3750 × 1916 px CSS**. Abajo todas las medidas están en px físicos = px CSS. Este dato explica la mitad de la queja: la
> UI tiene tamaños fijos en px pensados para 1440, y en esa pantalla se ve como un juguete.

## 1 · Veredicto

1. Al **visor** le dan bastante pantalla (≈83 % del alto útil en la pantalla grande). **La escena se ve pequeña porque la cámara encuadra mal**: la sala ocupa el 45 % del ancho y el 68 % del alto del visor, o sea **≈31 % de su área**. El resto es gris vacío.
2. El dock tiene **230 px de alto y ~3500 px de ancho sin nada** cuando no hay selección, y el botón «Añadir del catálogo…» abre un cajón que **tapa el visor**. A la vez sobra espacio y se tapa la escena.
3. En la escena vacía, **cuatro elementos se pisan en dos esquinas**: Capas sobre «Modo entrenamiento», las migas y el chip «ocultas», y «Pedir a la IA» sobre el selector «Lente». Además, las pestañas de herramientas salen truncadas («C… Cont… Calcul…») en una pantalla de 3750 px. Eso **se ve roto**.
4. Hay controles duplicados que se reparten la atención: la lista de compra aparece 2 veces como botón negro, el conteo de globos 3 veces, deshacer y rehacer 2 veces, «Forma guiada» 2 veces y la luz en 2 sitios. **Ningún botón se lee como la acción primaria**; el violeta acaba en botones secundarios.
5. La propuesta B aprobada está hecha a medias: existe la barra de abajo, pero **falta la tira del catálogo**, que es justo lo que llena la barra vacía. Sigue la franja «Generar imagen…» (P6) y quedan 5 o más capas sobre el visor (P4).

## 2 · Hallazgos (por severidad)

| # | Sev | Qué está mal | Por qué perjudica al decorador | Evidencia | Arreglo exacto |
|---|---|---|---|---|---|
| 1 | **P0** | **La cámara solo ajusta por el campo vertical.** `encuadrar()` toma `radio = max(x,y,z)·0,62` y lo encaja en el FOV vertical de 35°; `factorAspecto()` vale 1 siempre que aspect ≥ 1. En un visor de 3752×1597 (aspect 2,35), una sala de 5 m deja ver un ancho de ~13 m. | Delante del cliente la decoración se ve diminuta y rodeada de gris. Esta es **la causa principal** de «la escena se ve muy pequeña». | `01-vacia.png`: la sala va de x≈935 a 2613 (45 % del ancho) y de y≈566 a 1654 (68 % del alto), ≈31 % del área. `escena-globos.ts:1394-1413` (`factorAspecto`, `encuadrar`), también `:1416-1433` y `enfocar` `:1876-1889`. | Encuadrar por los dos ejes, igual que ya hace `verDesde` (`:1449-1450`): `dV = (alto/2)/tan(fov/2)`, `dH = (ancho/2)/(tan(fov/2)·aspect)`, `d = max(dV,dH)·1,08 + hondo/2`, con la caja proyectada en la dirección de vista (0,35; 0,25; 1). Restar del rectángulo útil las bandas tapadas (64 px arriba por la barra de herramientas y 56 px abajo por los chips) con `camara.setViewOffset` o con un margen asimétrico. Objetivo: que lo encuadrado ocupe **≥85 % del lado limitante** (hoy 68 %). |
| 2 | **P0** | **El dock queda vacío sin selección.** El título «Añadir a la escena» va seguido de 230×(W−240) px en blanco: `paleta` es `null` cuando no hay materiales y no hay nada más que mostrar. | Es lo primero que ve el decorador: una franja muerta del 12 % de la pantalla. «Mucho espacio mal aprovechado» describe esto literalmente. | `01-vacia.png`, y≈1773-2004 físicos, x 0→3510. `Taller3D.tsx:982` (`seleccion ? inspector : paleta`), `DockTaller.tsx:24-29`. | Hacer lo que dice B (`b-dock.tsx:61-78`): sin selección, el dock muestra **buscador + control segmentado (Estructuras · Decoraciones · Utilería · Ideas) + tira horizontal de miniaturas con foto real** (tarjeta de 132×100 px a ≥1920 y 112×84 px a 1280), que se arrastran al visor o se colocan con clic. A la derecha, una columna «Escena» de 320 px con piezas, globos, colores y «Sala y ambiente». |
| 3 | **P0** | **Cuatro cosas en `left-3 top-3`.** El botón Capas (z-30) tapa el botón «Modo entrenamiento» (z-10, `top-3.5`), las **migas de la selección** (z-20) y el chip «N ocultas · Mostrar todo» (`left-3.5 top-3.5`). | Con una pieza elegida, las migas («Escena › Muro 1 › Módulo 2»), que son la única forma de subir de nivel, quedan **debajo** de Capas. En la captura se lee «…amiento» asomando detrás de Capas: parece roto. | `01-vacia.png` (≈x 10-105, y 133-150 en la miniatura). `Taller3D.tsx:759` (Capas), `:780-788` (migas), `:812-816` (ocultas), `ModoEntrenamiento.tsx:57`. | Un solo contenedor `absolute left-3 top-3 flex items-center gap-2` en este orden: `[Capas] [migas] [N ocultas]`, como `b-dock.tsx:149-151`. «Modo entrenamiento» es una herramienta de rol, así que va al menú de la escena y no flota sobre el visor. |
| 4 | **P0** | **«Pedir a la IA» tapa el selector «Lente».** Los dos están anclados abajo a la derecha: el botón de IA en `bottom-3 right-3 z-20` y la fila de luz y lente en `bottom-[18px] … justify-between`. Abierta, la caja de IA (400×≤420 px) tapa además la esquina inferior derecha de la escena. | No se puede cambiar la lente sin cerrar la IA. Cuando se arregle el encuadre (#1), la decoración llegará a esa esquina y quedará tapada. | `01-vacia.png`: «Luz Neutra ▾ Le[…]» cortado por «Pedir a la IA» (≈x 2365-2565, y 1190 en la miniatura). `Taller3D.tsx:771-775` y `:834-845`. | Sacar Luz y Lente del visor y meterlas en **«Sala y ambiente»**, que ya existe y trata la misma cosa. Así la esquina inferior derecha queda solo para la IA. La caja abierta pasa a `w-[min(420px,28vw)]`, y mientras está abierta el encuadre (#1) reserva ese ancho a la derecha con `setViewOffset`. |
| 5 | **P0** | **Pestañas de herramientas truncadas en una pantalla enorme.** El bloque de pestañas tiene un ancho fijo de `lg:w-[22rem] xl:w-[24rem]` (384 px) para 6 pestañas, unos 64 px cada una, y los nombres se cortan: «C… Cont… Calcul… Talle… Boc… Entrena…». | Navegar exige adivinar. Con 3000 px libres a su derecha, parece un error de maquetación. | `01-vacia.png`, barra superior x 0-260 (miniatura). `barra-taller.ts:9-11`, `PestanasTaller.tsx:32-40` (`truncate`, `basis-0`). | Quitar el ancho fijo: las pestañas `w-auto` con `px-3` toman el ancho de su texto, y la reserva de la barra (`CLASE_RESERVA_BARRA`) se mide con el ancho real (variable CSS que fije `PestanasTaller` o un grid `grid-cols-[auto_1fr_auto]`). Por debajo de 1366 px, icono + nombre corto («Taller», «Bocetos»…), nunca «C…». |
| 6 | **P1** | **Densidad fija en px en pantallas grandes.** Hay texto de 11-13 px (`text-[11px]`, `text-xs`, `text-[13px]`), botones de 36 px y una barra de herramientas de unos 440 px en un visor de 3752. | Desde la silla del cliente no se leen ni los rótulos ni las cifras. La UI parece de otra resolución. | Rótulos del dock de 12 px en la captura; `ui-taller.ts:8-17` (`BTN`/`HERRAMIENTA` `h-9`, `text-[13px]`); `Inspector.tsx:77-89` (`text-[11px]`). | Escala del Taller por ancho: `.taller-3d { --u: clamp(1, (100vw - 1600px) / 2400px + 1, 1.3) }` y los tamaños en `calc(13px * var(--u))` en `ui-taller.ts` (BTN, HERRAMIENTA, FLOTANTE) y en los rótulos del dock. A 2560 da ≈1,15 y a 3750 ≈1,3. **No usar `zoom`** en el contenedor del lienzo, porque descuadra la conversión puntero→rayo de three.js. |
| 7 | **P1** | **La franja «▸ Generar imagen o renderizar 14 vistas»** ocupa 38 px a todo el ancho para una acción de rol que se usa pocas veces, con el aspecto de un `<details>` de depuración. | Roba alto al visor en todas las sesiones y mete ruido técnico («14 vistas») en la cara que ve el cliente. Es P6 de la lista aprobada, sin resolver. | `01-vacia.png` y≈95-121 (miniatura). `Taller3D.tsx:954`. | Llevar `ControlRender` dentro del diálogo «Foto realista» (pestaña «Render de 14 vistas», visible solo con `puedeRenderizar`) o al menú de la escena. Se recuperan 38 px. |
| 8 | **P1** | **Controles duplicados.** (a) Lista de compra: botón negro arriba y otro negro en el dock. (b) Conteo de globos 3 veces: barra superior, «Escena · 0 globos» en el dock y chip «0 piezas · 0 globos» en el visor. (c) Deshacer y rehacer arriba y otra vez en «Más parámetros». (d) «Forma guiada» en el dock y «Añadir › Forma guiada» dentro del cajón Añadir. (e) La luz en el visor y en «Sala y ambiente». | Cada duplicado divide la atención y ocupa sitio. Con tres botones negros (Guardar proyecto y la lista de compra ×2), ninguno se lee como primario. | `BarraSuperiorTaller.tsx:66-70`, `DockTaller.tsx:32-35`, `Taller3D.tsx:836-840`, `Inspector.tsx:300`, `Taller3D.tsx:715`. | (a) Dejar solo la de la barra superior; en el dock, la columna Escena muestra el resumen sin botón. (b) Un solo conteo: el de la barra superior, dentro del botón de la lista; quitar el chip del visor y dejar el número en la columna Escena solo como dato. (c) Quitar deshacer y rehacer de `MasParametrosDock`. (d) Quitar el botón de `panelAnadir`. (e) Ver #4. |
| 9 | **P1** | **«Añadir del catálogo…» abre un cajón de 360 px que tapa la izquierda del visor**, y el dock sigue vacío debajo. | El decorador pierde de vista justo la parte de la sala donde va a colocar la pieza, mientras 3500 px del dock no hacen nada. | `Taller3D.tsx:767-770` (`aside absolute inset-y-0 left-0 w-[min(360px,90vw)]`). | Con #2 el catálogo vive en el dock. Las «Decoraciones» de la galería y la ficha se abren en un `Sheet` del pool desde el control segmentado («Más orígenes…»), como dice B. |
| 10 | **P1** | **Columnas del Inspector en el dock con `flex-1 basis-0 min-w-[260px]`.** A 3750 cada sección se estira a ~550-600 px con ~250 px de contenido, y los campos quedan pegados a la izquierda con huecos. A 1280 (1040 px útiles) solo caben 4 columnas: el resto se desplaza en horizontal y queda oculto, y en `dueno-1` se ve «COLORES DE LA I» cortado. | En pantalla grande, aire sin sentido. En el portátil, lo importante (colores) desaparece fuera de la vista. | `Inspector.tsx:284` **(código)**; `dueno-1-barra-abajo.png` (x≈980-1140). | Columnas de ancho fijo según su contenido: Identidad 260 px, Medidas 300 px y Lugar 240 px, con `flex-none`. Solo **Colores** lleva `flex-1 min-w-[280px]` y las muestras se reparten con `flex-wrap`. A ≤1440, «Lugar» pasa a un popover desde Identidad, para que Colores siempre quede visible. |
| 11 | **P1** | **El dock mide 230 px fijos sea cual sea el alto.** En un portátil de 1280×720 útiles: 48 (barra) + 38 (franja) + 230 = 316 px de UI, y el visor se queda en **404 px (56 %)**. | En el portátil del decorador la escena queda encajonada. | `DockTaller.tsx:24` (`min-[1024px]:h-[230px]`). | Dock de `h-[clamp(168px,22vh,240px)]` que se pliega a una barra de 44 px con un control «▾ Ocultar barra» (atajo `Tab`). Con #7, el visor a 1280×720 pasa a 504 px (70 %). |
| 12 | **P1** | **La columna «Escena» (240 px) es una pila de 4 botones** sin relación entre sí: tres para añadir y la lista de compra. | Es la zona más visible del dock y no informa de nada: el dato útil (piezas, globos, colores de la escena) no está. | `01-vacia.png` (x≈2410-2565 en la miniatura). `DockTaller.tsx:30-36`. | Convertirla en el **resumen** de B (`b-dock.tsx:68-76`): «1 pieza · 112 globos · sala 5×4 m», muestras de colores con «Cambiar» y un botón secundario «Sala y ambiente». «Añadir» y «Forma guiada» pasan a la cabecera de la tira del catálogo. Ancho de 320 px. |
| 13 | **P2** | **DockModulo** usa enlaces subrayados de `text-[10px]` repetidos en cada globo («Cambiar tamaño de este globo», «Quitar globo»), muestras de 28 px, colores escritos a mano (`bg-white text-[#171717]`) y un botón secundario en violeta («Añadir globo al cuarteto»). | Es ilegible y difícil de tocar; el violeta, que debería marcar lo primario, se gasta en una acción secundaria. | `DockModulo.tsx:31-35, 52-58` **(código)**. | Seguir B (`b-dock.tsx:104-116`): cuarteto en miniatura 2×2 con el globo elegido marcado; un solo bloque «Color del globo N» con muestras de 36 px y un control segmentado de alcance («Este globo · Todo el cuarteto · Todos»); «Cambiar tamaño» y «Quitar» como botones `BTN` una sola vez. El botón violeta solo para «Crear forma» en la forma guiada. |
| 14 | **P2** | **Fondo del visor gris (#eceef2) fuera de la sala.** Con el encuadre actual, ~70 % del visor es gris liso. | Refuerza la sensación de vacío y quita contraste a una sala de colores claros. | `01-vacia.png`. | Tras #1 el problema se reduce. Aun así, un fondo `#f6f6f7` con un degradado suave al piso, o el color de la pared de la sala, integra mejor. |
| 15 | **P2** | **«Guardar proyecto» negro al lado de «Sin guardar».** Compite con la lista de compra como primario. | Hay dos acciones fuertes en la misma barra. | `01-vacia.png` (x≈435-525 en la miniatura). | «Guardar proyecto» como `BTN` secundario; que solo se resalte (borde oscuro) cuando hay cambios sin guardar. |

## 3 · Layout propuesto

Reglas comunes a las tres anchuras:

- Barra superior de 48 px (52 px a ≥2560 por `--u`): `[pestañas auto] [nombre ▾ · estado] … [↶ ↷] [Foto realista] [⇩] [■ Lista de compra · N globos]`. **Es el único primario**, en negro casi puro. El violeta se reserva para el CTA del paso activo («Crear forma», «Colocar», «Enviar» en la IA).
- Sin la franja «Generar imagen…».
- Sobre el visor solo hay tres zonas: **arriba a la izquierda** `[Capas][migas][N ocultas]`, **arriba en el centro** la barra de herramientas y **abajo a la derecha** la IA. No hay contador ni luz y lente sobre el visor. Los avisos van abajo en el centro.
- La cámara encuadra por los dos ejes y tiene en cuenta la IA abierta (#1).
- El dock tiene la altura `clamp(168px, 22vh, 240px)`, se puede plegar y siempre tiene la columna Escena de 320 px a la derecha (260 px a 1280).

### 1920 × ~960 útiles (referencia)

```
┌Taller·Bocetos·Contenido·Calculadora·Conteo·Entrenar│ Boda Ana ▾ · Guardado    ↶ ↷ [Foto realista] ⇩ [■ Lista de compra · 0 globos]┐ 48
├────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│[Capas]                        [↖ ⟳ ↕ ✋ | Frente Arriba 3D | 📏 ✦ ⛶]                                                         │
│                                                                                                                            │
│                       ┌──────────── sala / decoración encuadrada al 85 % del lado limitante ─────────────┐                 │ visor
│                       │                                                                                 │                 │ ≈716 px
│                       └─────────────────────────────────────────────────────────────────────────────────┘                 │ (75 %)
│                                                                                                     [✦ Pedir a la IA]       │
├──────────────────────────────────────────────────────────────────────────────────────────────┬─────────────────────────────┤
│ VACÍA: Añadir a la escena  [🔍 Buscar…][Estructuras|Decoraciones|Utilería|Ideas] [+Forma guiada]│ Escena                       │ 196
│ [img][img][img][img][img][img][img][img][img][img][img] →  (132×100, arrastra o clic)           │ La sala está vacía.          │
│                                                                                                │ [☀ Sala y ambiente]          │
└────────────────────────────────────────────────────────────────────────────────────────────────┴─────────────────────────────┘
```

- **Estructura elegida**: migas `Escena › Muro 1` arriba a la izquierda y etiqueta sobre la pieza. El dock muestra
  `| Muro de globos 1 · Decoración · 826 globos  [Más parámetros][⧉][🗑] (260) | Medidas: Ancho/Alto/Prof. (300) | Colores de la pieza: muestras + «Cambiar» (flex-1) | Lugar: piso/pared, giro (240) | Escena (320) |`.
  Ancho útil: 1920 − 320 = 1600; las columnas fijas suman 800, así que Colores recibe 800 px y cabe sin desplazar.
- **Módulo elegido**: migas `Escena › Muro 1 › Módulo 3`. El dock muestra
  `| ▦ cuarteto 2×2 + nombre (240) | Color del globo 2: muestras 36 px (flex-1) | Alcance [Este globo|Cuarteto|Todos] + nota «cambia el globo 2 en 28 cuartetos» (320) | Formato [R-5 … LOL-12], Cambiar tamaño, Quitar (300) | Escena (320) |`.

### 1280 × ~720 útiles (portátil)

```
┌[▦ Taller ▾]│ Boda Ana ▾ ·✓   ↶ ↷ [📷] ⇩ [■ 0]┐ 48   (las pestañas pasan a un menú o a icono + nombre corto)
├──────────────────────────────────────────────┤
│[Capas][Escena›Muro 1]   [herramientas, solo iconos]│
│                                              │ visor ≈504 px (70 %)
│        decoración al 85 %                    │
│                                 [✦ IA]       │
├───────────────────────────────┬──────────────┤
│ catálogo / columnas (1020)    │ Escena (260) │ 168, plegable a 44
└───────────────────────────────┴──────────────┘
```

- **Vacía**: tira de miniaturas de 112×84 px. El buscador y el control segmentado van en una fila de 32 px.
- **Estructura**: Identidad 240, Medidas 280, Colores flex-1 (≥440). «Lugar» pasa a un popover desde Identidad.
- **Módulo**: cuarteto 200, Color del globo flex-1, Alcance 260. Formato y tamaño van en un popover «Tamaño ▾».

### 2560 × ~1300 útiles (y la pantalla del dueño a 3750 de escala efectiva, igual con `--u` mayor)

```
┌Taller · Bocetos · Contenido · Calculadora · Conteo · Entrenar │ Boda Ana ▾ · Guardado      ↶ ↷ [Foto realista] ⇩ [■ Lista de compra · 826 globos]┐ 52
├──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│[Capas][Escena › Muro 1 › Módulo 3]               [herramientas, 44 px, --u≈1,15]                                                              │
│                                                                                                                                              │ visor
│                          decoración al 85 % del lado limitante                                                         ┌─ IA abierta ─┐       │ ≈1028 px
│                          (la cámara deja libre el ancho de la caja IA)                                                 │ 420 px       │       │ (79 %)
│                                                                                                                        └──────────────┘       │
├────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┬─────────────────────────┤
│ columnas del estado, texto a 15 px, muestras 40 px                                                                  │ Escena (360)            │ 220
└────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┴─────────────────────────┘
```

- **Vacía**: tira de 150×112 px; caben unas 13 a la vista. A la derecha, la columna Escena.
- **Estructura**: las mismas columnas fijas × `--u`. Colores recibe ~1100 px: las muestras en dos filas y, debajo, «Colores de la escena» para reemplazar.
- **Módulo**: el cuarteto a 2× (globos de 28 px), alcance y nota, y el formato en la misma fila. No hace falta desplazar nada.

Proporción del visor, hoy → propuesta: 1280×720 **56 % → 70 %**; 1920×960 **67 % → 75 %**; 2560×1300
**76 % → 79 %**. Más importante: la parte del visor que ocupa la escena pasa de **≈31 % a ≈60-70 %** con #1.

## 4 · Los 10 cambios por los que empezar (en orden)

1. **Encuadre por los dos ejes** en `encuadrar`, `reencuadrarConLaLente` y `enfocar` (`escena-globos.ts:1394-1433, 1876`), con margen de 1,08 y descontando las bandas de la UI que flota. Es el cambio que más se nota y el más barato.
2. **Tira del catálogo en el dock vacío** (B) y fuera el cajón de 360 px que tapa el visor (`Taller3D.tsx:767-770, 982`).
3. **Pestañas de herramientas de ancho automático**, sin «C…» (`barra-taller.ts`, `PestanasTaller.tsx`).
4. **Un solo grupo arriba a la izquierda** `[Capas][migas][ocultas]`, con «Modo entrenamiento» movido al menú de la escena (`Taller3D.tsx:759-788, 812`, `ModoEntrenamiento.tsx:57`).
5. **Luz y lente dentro de «Sala y ambiente»**, con la esquina inferior derecha solo para la IA. Quitar el chip contador del visor (`Taller3D.tsx:834-845`).
6. **Quitar la franja «Generar imagen o renderizar 14 vistas»** y llevar `ControlRender` al diálogo de foto realista (`Taller3D.tsx:954`).
7. **Quitar duplicados**: la lista de compra del dock, deshacer y rehacer de «Más parámetros», «Añadir › Forma guiada», y dejar «Guardar proyecto» como secundario (`DockTaller.tsx:35`, `Inspector.tsx:300`, `Taller3D.tsx:715`, `BarraSuperiorTaller`).
8. **Columna «Escena» como resumen** de 320 px (piezas, globos, sala, colores, «Sala y ambiente») en lugar de 4 botones (`DockTaller.tsx:30-36`).
9. **Columnas del Inspector de ancho fijo**, con solo Colores flexible y Lugar en un popover a ≤1440 (`Inspector.tsx:284`). Dock de alto `clamp(168px,22vh,240px)` y plegable (`DockTaller.tsx:24`).
10. **Escala `--u` según el ancho** para tipografía, botones y muestras (`ui-taller.ts` y rótulos del dock), y **DockModulo** rehecho como en B, con un solo violeta (`DockModulo.tsx`).

**Límites de esta revisión:** no capturé los estados «estructura elegida» y «módulo elegido» del build actual. #10 y #13
salen del código y de `dueno-1`, que es anterior al arreglo del dock. Conviene una captura de Runner a 1280, 1920 y 2560
con esos dos estados antes de cerrar el rediseño.
