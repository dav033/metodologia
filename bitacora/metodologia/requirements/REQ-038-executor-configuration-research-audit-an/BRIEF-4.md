# Owner brief addendum 3 (verbatim, 2026-12-04, session 4cb8a5ce)

---

Autorizadas ambas propuestas, con un cambio de prioridades.

## Presupuesto

Autorizo superar el punto de control de USD 40 hasta un nuevo punto de control de USD 60 acumulados en Claude.

El presupuesto máximo original de USD 135 sigue vigente. No implica autorización para consumirlo íntegramente sin reevaluar el retorno experimental.

## Prioridad 1 — Terra High

Relanza Terra.

Completa:

- Las dos celdas pendientes.
- Las repeticiones controladas de ex-03.
- Las seis tareas de selección con las configuraciones comparables de Sonnet.

Ejecuta una tanda a la vez y controla la carga.

Necesitamos comparaciones absolutas de coste, corrección, tiempo y comportamiento.

Busca especialmente familias donde Terra pueda igualar o superar a Sonnet, no solamente situaciones donde falle.

## Prioridad 2 — Sonnet High

Mantén tres configuraciones candidatas:

- Naked.
- E01 mínimas.
- E10 Ponytail recortado.

No declares todavía E10 ganador definitivo. Su ahorro parece más consistente en la comparación conjunta, pero E01 presenta menor coste por éxito en la selección.

Repite ex-12 con las tres configuraciones después de obtener los primeros resultados comparables de Terra.

Conserva los mismos límites presupuestarios por tarea y criterios de aceptación.

Investiga por qué Naked agotó USD 3 y qué hicieron diferente E01 y E10.

## Prioridad 3 — Tareas discriminantes

No sigas acumulando tareas donde todas las configuraciones obtienen éxito con facilidad.

Introduce problemas capaces de revelar diferencias en:

- Razonamiento algorítmico.
- Debugging indirecto.
- Implementación mecánica extensa.
- Seguimiento de especificaciones.
- Recuperación de errores propios.
- Cambios transversales.
- Concurrencia y estado.
- Calidad de implementación.

Incluye también tareas sencillas para identificar el punto dulce económico de Terra.

Selecciona las tareas antes de conocer sus resultados.

Reserva un conjunto independiente para el holdout final.

## Configuraciones descartadas provisionalmente

Suspende TDD, Karpathy y verificación como configuraciones generalistas.

Solo vuelve a evaluarlas si existe una hipótesis específica sobre una familia de tareas donde puedan aportar valor.

## Análisis

Actualiza los seis entregables de D-311 con los nuevos resultados.

Quiero conocer especialmente:

- Diferencias de comportamiento entre ambos modelos.
- Causas observables de sus fallos.
- Fortalezas por familia de tareas.
- Coste por éxito.
- Sensibilidad a instrucciones.
- Capacidad de recuperación.
- Señales que permitan seleccionar un modelo antes de ejecutar una tarea.

Distingue efectos del modelo, del harness y de la configuración.

No construyas todavía el mecanismo de routing.

Al alcanzar USD 60, entrega un nuevo informe y una propuesta de experimentos restantes ordenada por valor informativo.

Continúa autónomamente dentro de estos límites.
