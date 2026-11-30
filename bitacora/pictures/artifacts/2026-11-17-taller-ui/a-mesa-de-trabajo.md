# A · Mesa de trabajo

**Idea:** tres columnas fijas y una sola regla: *a la izquierda lo que hay y lo que puedes añadir, al centro el visor,
a la derecha las propiedades de lo elegido*. Sin modo «Editar sola»: las migas Escena › Arco clásico › Cuarteto 14 ›
Globo 2 cambian de nivel y la columna derecha muestra los parámetros de ese nivel.

**Problemas que resuelve:** P1 (el riel de 4 iconos y los accesos repetidos a Decoraciones pasan a 2 pestañas,
Escena | Añadir), P2 y P3 (parámetros completos en un solo panel, sin modo aparte), P4 (en el visor quedan la barra de
herramientas, el contador y «Luz y lente»), P5 (la IA va al pie de propiedades con el alcance de la selección, no en
una pestaña rival), P6 (las barras de plantilla/render van al menú de la escena), P7 (fondo blanco, activo en tinta,
morado solo en «Lista de compra» y «Crear»), P8 (tablet: visor arriba y las dos columnas debajo, sin hoja oculta),
P11 (Pintar, Duplicar y «Más» visibles en la barra de contexto). P9 parcial: resumen de la lista en «Escena», la
lista completa sigue en diálogo. P10 parcial: «Añadir» ordenado, la forma guiada empieza tocando una tarjeta.

**Motores nuevos:** módulos en el árbol y en propiedades; migas en la barra de contexto; forma guiada = tarjeta →
boceto en el visor → medidas en propiedades → «Crear arco» en la barra de contexto.

**A cambio:** el visor pierde ~620 px de ancho a 1440 (queda ~816 px); el árbol y el catálogo no se ven a la vez.

**Coste de migración: M.** Reubica componentes que existen (PanelPiezas, PanelAnadir, Inspector + ParametrosPieza
fusionados, ComposicionIA). Lo caro es retirar el editor solitario (su deshacer propio y «Listo/Cancelar»).

**Pool `@bitacora/ui`:** Button, Tabs (`line`), Breadcrumb, Input, Slider, Skeleton; Dialog para lista/foto/ficha,
DropdownMenu para «Más acciones». Composición propia: muestra de color del globo, control segmentado (falta
`toggle-group` en el pool), capas del visor.
