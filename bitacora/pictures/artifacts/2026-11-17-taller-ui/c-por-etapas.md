# C · Por etapas

**Idea:** el trabajo se ordena como el decorador planea un evento: **1 Sala · 2 Estructuras · 3 Detalles y colores ·
4 Revisar y comprar**. Un paso a paso bajo la barra elige la etapa (se puede saltar a cualquiera, nada se bloquea).
Cada etapa trae su panel izquierdo (de dónde eliges) y su panel derecho (qué ajustas); el visor no cambia.

**Problemas que resuelve:** P1 (cada cosa tiene una etapa: Sala en 1, estructuras e ideas en 2, decoraciones
colgadas, pintura y colores en 3), P2/P3, P5 (IA en una franja bajo el visor con el alcance elegido), P6, P7, P8
(tablet: visor + los dos paneles de la etapa), P9 (la etapa 4 muestra la lista completa, productos de tienda, hoja de
armado, foto realista y entrega sin diálogos), P10 (la forma guiada es la etapa 2), P11 (Pintar y Colores de la
escena a la vista en la etapa 3).

**Motores nuevos:** forma guiada en la etapa 2; módulos y globos en la etapa 3 con árbol y migas.

**A cambio:** quien ya sabe trabajar salta entre etapas a menudo (p. ej. cambiar un color en la 4 obliga a volver a
la 3); hay que decidir dónde vive lo que encaja en dos etapas; más clics para tareas cortas.

**Coste de migración: L.** Estado nuevo (etapa), reparto de todo el contenido por etapa y criterios de qué se ve en
cada una.

**Pool `@bitacora/ui`:** Button, Slider, Switch, Breadcrumb, Input; Dialog para la ficha. Propio: el paso a paso
(no hay `stepper` en el pool: proponerlo al pool), control segmentado, muestras.
