# HQ — planificación y memoria

Conserva requisitos, planes aprobados y bitácora en archivos.

1. Elige el proyecto y revisa su contexto y los repositorios afectados.
2. Aclara requisitos y prepara un plan proporcional al trabajo.
3. Obtén la aprobación de David antes de ejecutar cambios de alcance significativo.
4. Ejecuta directamente en la sesión actual, usando el repositorio correspondiente como directorio de trabajo.
5. Verifica el comportamiento y registra resultados, decisiones, pendientes y próximos pasos.

Por decisión de David del 2026-11-23 (metodologia D-299 / REQ-032), no hay scheduler,
motores de orquestación durables ni UI de metodología. Los subagentes de vida corta sí están
permitidos (D-300): la sesión actual coordina, revisa sus cambios y verifica.
No arranques servidores de bitácora ni reanudes ejecuciones históricas.
