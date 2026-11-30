# D · Hoja de armado viva

**Idea:** la decoración se edita como una **hoja** junto al visor. Cada estructura es una fila (medidas, lugar,
globos, colores) que se abre en sus módulos y cada módulo en sus globos: la jerarquía estructura › módulo › globo
*es* la hoja. La fila elegida abre su editor en el sitio; la **lista de compra es el pie siempre visible**. Visor y
hoja comparten la selección. Una forma guiada es una fila «borrador» hasta pulsar «Crear».

**Problemas que resuelve:** P1 (la hoja es el único índice; catálogo e ideas en una hoja lateral), P2/P3, P5 (la IA
encima de la hoja con el alcance de la fila elegida), P6, P7, P9 (la lista nunca se esconde), P10 (borrador con
medidas antes de armar), P11 (acciones en el editor de la fila). P4: el visor solo lleva herramientas y «Foto
realista». P8: tablet = visor arriba y hoja abajo.

**Motores nuevos:** módulos y globos como filas con sangría; el alcance de la IA sigue a la fila; forma guiada como
fila borrador + boceto en el visor.

**A cambio:** el visor es más pequeño (~780 px a 1440); arrastrar del catálogo al visor queda más lejos; menos
«juego» visual, más hoja de cálculo: muy bueno para cotizar, menos para explorar ideas.

**Coste de migración: L.** Editor en tabla nuevo con filas anidadas, editores en línea y selección sincronizada;
aprovecha los datos de ListaCompra y HojaArmado.

**Pool `@bitacora/ui`:** Table, Button, Slider, Input; Sheet para el catálogo, DropdownMenu para «Más acciones».
Propio: control segmentado, muestras, filas anidadas.
