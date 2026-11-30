# Taller 3D — 4 propuestas de interfaz (2026-11-17)

Borrador del Designer, **no aprobado**. Solo propuestas: no se tocó el código de la app.

- `index.html` — comparación, inventario (nada se pierde) y recomendación. Ábrelo primero.
- `a-mesa-de-trabajo.html` + `a-mesa-de-trabajo.md`
- `b-visor-pleno.html` + `b-visor-pleno.md`
- `c-por-etapas.html` + `c-por-etapas.md`
- `d-hoja-de-armado-viva.html` + `d-hoja-de-armado-viva.md`
- `src/` — el TSX de cada mockup (componentes reales de `@bitacora/ui`, tema `pictures`) e imágenes.

Cada HTML es autocontenido (sin red). Arriba hay una barra de mockup: **Vista** (Escritorio 1440 / Tablet 820),
**Estado** (Escena · Estructura elegida · Módulo › globo elegido · Crear forma guiada · Escena vacía), Tema y Movimiento.

Reconstruir: `python3 ~/.claude/skills/metodologia/scripts/bitacora.py --project pictures components mockup build src/<x>.tsx --out <x>.html`.

Datos de ejemplo: un arco clásico R-12 de 28 cuartetos = 112 globos (48 × 970 Reflex Dorado, 32 × 080 Fashion Negro,
32 × 005 Fashion Blanco; los tres colores existen en R-12 según `contracts/domain/v1/sempertex/tabla-color.json`).
Imagen del visor: render Cycles de ese arco (`pictures-infra/boceto-lab-2/estructuras-3d`). Tarjetas: renders de
estructuras y fotos de referencia que ya están en `public/biblioteca-sempertex/referencias`.
