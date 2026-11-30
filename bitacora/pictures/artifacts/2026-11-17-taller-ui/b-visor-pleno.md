# B · Visor pleno y barra de abajo

**Idea:** el visor ocupa todo el ancho. Todo lo que se edita vive en **una barra contextual abajo** cuyas columnas
cambian con el nivel elegido: escena → tira del catálogo con fotos reales y resumen; estructura → medidas, globos,
colores, lugar; módulo → cuarteto, color del globo y alcance; forma guiada → sus tres pasos en fila. El árbol es
«Capas» a demanda; las migas flotan arriba a la izquierda; la IA es una caja sobre el visor.

**Problemas que resuelve:** P1 (sin riel: catálogo en la barra, árbol en Capas), P2/P3 (sin modo aparte), P5 (la IA
se ve a la vez que las propiedades), P6, P7, P8 (el mismo modelo sirve a tablet: barra más alta y apilada), P10 (la
forma guiada es la misma barra, paso a paso). P4 solo parcial: siguen 5 capas sobre el visor (Capas+migas,
herramientas, contador, IA). P9 no: la lista sigue en diálogo. P11 parcial.

**Motores nuevos:** módulos y globos como columnas de la barra; migas flotantes; forma guiada horizontal.

**A cambio:** la barra roba ~214 px de alto (con visor apaisado, a 1440 queda ~640 px de alto); editores con muchos
parámetros (orgánicos, figuras, mesas) no caben en fila y obligan a desplazar en horizontal; el árbol escondido
dificulta escenas con muchas piezas.

**Coste de migración: L.** Cada editor de parámetros (ParametrosPieza, PanelEscena, EditoresFiguras…) debe
rediseñarse en columnas horizontales.

**Pool `@bitacora/ui`:** Button, Breadcrumb, Slider, Input; Popover para Capas, Sheet para «Más orígenes» y la ficha.
Propio: tira del catálogo, control segmentado, muestras.
