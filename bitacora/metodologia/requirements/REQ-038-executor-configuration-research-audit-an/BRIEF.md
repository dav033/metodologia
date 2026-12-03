# Owner brief (verbatim, 2026-12-03, session 4cb8a5ce)

Owner message alongside it: "haz las prubeas en un entorno aisaldo de pictures uqe es de lejos nuestra codebase mas complejta"

---

# Metodología — Investigación, auditoría y optimización experimental del Executor

## 1. Misión

Diseñar, investigar, construir y evaluar experimentalmente configuraciones para el agente Executor de Metodología.

Los dos modelos prioritarios son:

- Sonnet High.
- Terra High.

El objetivo es mejorar su capacidad efectiva de implementación de software mediante instrucciones, skills, herramientas y estrategias de ejecución.

No presupongas que añadir capacidades mejora el rendimiento.

La investigación anterior del Explorer demostró que, entre las configuraciones evaluadas, un agente sin skills ni MCP adicionales obtuvo los mejores resultados.

Utiliza esa experiencia como precedente metodológico: toda complejidad adicional debe justificar experimentalmente su existencia.

## 2. Delimitación del Executor

El Executor recibe una tarea definida, contexto relevante, restricciones y criterios de aceptación.

Sus responsabilidades son:

- Comprender la intervención solicitada.
- Inspeccionar el código directamente relacionado.
- Implementar la solución.
- Resolver dificultades técnicas durante la implementación.
- Escribir o modificar pruebas cuando sea necesario.
- Ejecutar verificaciones locales.
- Corregir defectos encontrados.
- Limpiar los artefactos generados.
- Entregar código funcional y evidencias verificables.

No son responsabilidades del Executor:

- Diseñar la arquitectura general.
- Planificar proyectos.
- Descomponer historias de usuario.
- Realizar exploraciones generales del repositorio.
- Gestionar otros agentes.
- Seleccionar modelos.
- Gestionar cuotas.
- Gestionar worktrees.
- Integrar ramas.
- Emitir el veredicto independiente final.
- Modificar producción.
- Rediseñar interfaces visuales sin una especificación.

Estas responsabilidades pertenecen al orquestador, Explorer, Planner, Designer, Validator, Integrator o a las restricciones arquitectónicas del propio proyecto.

No introduzcas skills que dupliquen esas responsabilidades.

## 3. Recuperación del conocimiento existente

Antes de comenzar:

- Lee la documentación y bitácora de Metodología.
- Recupera los experimentos realizados sobre el Explorer.
- Recupera los resultados de tool pruning.
- Identifica los mecanismos existentes de instrumentación y benchmark.
- Recupera configuraciones disponibles de Sonnet y Terra.
- Identifica skills, MCP y configuraciones que ya hayan sido evaluados.
- Comprueba las versiones exactas de modelos, harnesses y herramientas.
- Reutiliza la infraestructura experimental existente.

No construyas otro sistema de benchmarks si ya existe uno que puede adaptarse.

No repitas experimentos anteriores sin una razón técnica.

## 4. Investigación externa obligatoria

Realiza una investigación amplia y actualizada sobre configuraciones para agentes de programación.

Busca en:

- GitHub.
- Documentación oficial de proveedores de modelos.
- Repositorios de agent skills.
- Publicaciones académicas.
- Informes técnicos.
- Benchmarks reproducibles.
- Experiencias documentadas de desarrolladores.

Investiga específicamente:

- Coding agent skills.
- System prompts para agentes de implementación.
- Test-driven development para agentes.
- Debugging sistemático.
- Verification loops.
- Surgical code changes.
- Agent instruction following.
- Context engineering.
- Tool pruning.
- Prompt ablation.
- Agent scaffolding.
- Feedback loops.
- Self-verification.
- Test generation.
- Property-based testing.
- Model-specific prompting.
- Impacto de AGENTS.md y CLAUDE.md.
- Progressive disclosure de skills.
- Efectos de instrucciones redundantes o contradictorias.
- Diferencias de comportamiento entre modelos de Anthropic y OpenAI.

No limites la investigación a las colecciones que se mencionan a continuación.

Busca alternativas pequeñas, especializadas y recientes.

Distingue claramente entre:

- Popularidad.
- Afirmaciones comerciales.
- Experiencias anecdóticas.
- Evidencia experimental reproducible.
- Resultados aplicables a nuestros modelos.

No consideres una skill buena únicamente porque tenga muchas estrellas en GitHub.

## 5. Colecciones candidatas iniciales

Investiga y audita como mínimo:

### Superpowers

https://github.com/obra/superpowers

Candidatas:

- test-driven-development
- systematic-debugging
- verification-before-completion
- executing-plans, únicamente si puede separarse de la planificación y coordinación.

### Matt Pocock Skills

https://github.com/mattpocock/skills

Candidatas:

- tdd
- diagnosing-bugs
- implement
- Otras skills relevantes de implementación.

### Everything Claude Code

https://github.com/affaan-m/ECC

Verifica el repositorio y las rutas actuales.

Candidatas:

- verification-loop
- tdd-workflow
- coding-standards
- Otras instrucciones relevantes para implementación.

### Karpathy Guidelines

https://github.com/multica-ai/andrej-karpathy-skills

Investiga su capacidad de reducir:

- Sobreingeniería.
- Cambios innecesarios.
- Complejidad accidental.
- Desviaciones de alcance.

### Trail of Bits

https://github.com/trailofbits/skills

Investiga:

- property-based-testing
- Skills de implementación segura.
- Técnicas de comprobación relevantes.

Excluye aquellas que correspondan exclusivamente al agente Validator.

### Vercel Agent Skills

https://github.com/vercel-labs/agent-skills

Investiga únicamente capacidades de implementación técnica de frontend.

Excluye diseño visual, planificación y decisiones arquitectónicas generales.

### Otras colecciones

Busca activamente alternativas a todas las anteriores.

No presupongas que las skills más conocidas son las mejores.

## 6. Auditoría estática de cada skill

Descarga las candidatas en un entorno experimental aislado.

No las instales globalmente ni contamines las configuraciones actuales de Claude Code y Codex.

Fija los commits exactos de los repositorios.

Lee íntegramente las instrucciones principales y las referencias transitivas relevantes.

Para cada skill registra:

- Nombre y procedencia.
- Versión o commit.
- Licencia.
- Propósito.
- Número de tokens de las instrucciones principales.
- Coste potencial de referencias adicionales.
- Herramientas requeridas.
- Dependencias.
- Scripts ejecutables.
- Permisos.
- Compatibilidad con Sonnet.
- Compatibilidad con Terra.
- Dependencias de otras skills.
- Instrucciones obligatorias.
- Instrucciones opcionales.
- Comportamientos que pretende modificar.
- Solapamiento con otras skills.
- Solapamiento con instrucciones nativas del modelo.
- Solapamiento con responsabilidades de otros agentes.
- Riesgos.
- Posibles contradicciones.
- Evidencia publicada de efectividad.

Identifica especialmente instrucciones que:

- Obligan a solicitar aprobación humana innecesariamente.
- Fuerzan TDD incluso cuando no es apropiado.
- Introducen planificación extensa.
- Promueven sobreingeniería.
- Generan pruebas triviales.
- Obligan a utilizar herramientas innecesarias.
- Multiplican los pasos de verificación.
- Requieren cargar documentación extensa.
- Incentivan modificaciones fuera del alcance.
- Introducen una arquitectura propia de coordinación.
- Intentan sustituir las responsabilidades del orquestador.

Audita los scripts antes de ejecutarlos.

No concedas acceso innecesario a credenciales, red o repositorios.

## 7. Clasificación por capacidades

No organices las skills exclusivamente por repositorio de procedencia.

Clasifícalas por las capacidades que pretenden mejorar.

### A. Disciplina de implementación

- Cambios mínimos.
- Respeto del alcance.
- Simplicidad.
- Reutilización apropiada.
- Evitar sobreingeniería.
- Eliminar implementaciones obsoletas.

### B. Testing

- TDD.
- Pruebas de comportamiento.
- Pruebas de regresión.
- Property-based testing.
- Selección de pruebas relevantes.
- Calidad de aserciones.

### C. Debugging

- Reproducción.
- Investigación de causa raíz.
- Formulación de hipótesis.
- Instrumentación.
- Corrección sistemática.

### D. Verificación

- Comprobación de criterios de aceptación.
- Ejecución de tests.
- Revisión local del diff.
- Verificación de resultados observables.
- Evidencia antes de declarar éxito.

### E. Higiene

- Eliminación de artefactos temporales.
- Retirada de código sustituido.
- Prevención de código muerto.
- Control de dependencias innecesarias.
- Prevención de residuos experimentales.

### F. Especialización técnica

- React.
- TypeScript.
- Python.
- Algoritmos.
- Integraciones.
- Persistencia.
- Seguridad durante la implementación.

La arquitectura no constituye una familia experimental del Executor en esta fase.

## 8. Hipótesis por modelo

No trates Sonnet y Terra como modelos intercambiables.

Establece hipótesis separadas basadas en:

- Comportamientos observados en nuestros experimentos.
- Documentación oficial.
- Tendencias registradas en tareas reales.
- Defectos recurrentes.
- Uso de herramientas.
- Consumo de contexto.
- Capacidad de mantener instrucciones durante tareas largas.
- Tendencia a sobreimplementar.
- Tendencia a declarar éxito prematuramente.
- Calidad de pruebas generadas.
- Capacidad de resolver errores durante la ejecución.

No inventes características de los modelos.

Distingue observaciones demostradas de hipótesis experimentales.

Una skill puede mejorar significativamente Sonnet y perjudicar Terra, o viceversa.

El objetivo no es obtener una configuración universal, sino la mejor configuración demostrada para cada modelo.

## 9. Configuraciones experimentales iniciales

Construye configuraciones aisladas y reproducibles.

### E00 — Naked

- Modelo High.
- Herramientas nativas.
- Prompt mínimo del Executor.
- Sin skills adicionales.
- Sin MCP adicionales.
- Sin instrucciones experimentales.

Conserva las restricciones obligatorias del repositorio y el entorno. Naked no significa permitir modificaciones inseguras o ignorar contratos.

### E01 — Minimal Instructions

- E00.
- Instrucciones propias y compactas.
- Cambios mínimos.
- Respeto del alcance.
- Verificación proporcional.
- Limpieza posterior.

### E02 — Karpathy

- E00.
- Karpathy Guidelines.

### E03 — Strict TDD

- E00.
- Superpowers test-driven-development.

### E04 — Behavioral TDD

- E00.
- Matt Pocock TDD.

### E05 — Systematic Debugger

- E00.
- Superpowers systematic-debugging.

### E06 — Feedback Debugger

- E00.
- Matt Pocock diagnosing-bugs.

### E07 — Verification

- E00.
- Superpowers verification-before-completion.

### E08 — Verification Loop

- E00.
- ECC verification-loop.

### E09 — Property Executor

- E00.
- Trail of Bits property-based-testing.

### E10 — Candidate

- La mejor alternativa adicional encontrada durante la investigación.

Estas configuraciones son candidatas, no un requisito de ejecutar todas indiscriminadamente.

Descarta antes del benchmark las configuraciones incompatibles, redundantes o que invadan responsabilidades ajenas.

Registra los motivos.

No cargues simultáneamente múltiples skills de la misma familia en esta fase.

## 10. Banco de tareas

Construye un banco experimental basado principalmente en problemas reales de nuestros proyectos.

Prioriza commits históricos de Pictures anteriores a la solución de problemas conocidos.

No utilices las soluciones históricas como única implementación válida.

Cada tarea debe disponer de:

- Commit inicial.
- Descripción.
- Contexto del Explorer, cuando corresponda.
- Criterios de aceptación.
- Restricciones.
- Dificultad estimada.
- Familia.
- Pruebas visibles.
- Pruebas independientes.
- Regresiones conocidas.
- Presupuesto máximo.
- Procedimiento de evaluación.

Incluye distintas familias de tareas:

### Implementación sencilla

- Añadir comportamiento pequeño.
- Modificar una validación.
- Implementar una regla concreta.
- Cambiar un componente.

### Implementación compleja

- Introducir funcionalidades que afecten varios archivos.
- Modificar una regla comercial.
- Implementar comportamiento nuevo dentro de contratos existentes.

### Debugging

- Error fácilmente reproducible.
- Defecto con causa indirecta.
- Contaminación de estado.
- Regresión histórica.
- Problema de concurrencia.

### Testing

- Implementación con garantías insuficientes.
- Corrección que requiera una regresión.
- Algoritmo que admita pruebas de propiedades.

### Integración

- Contratos entre servicios.
- Manejo de errores.
- Serialización.
- Persistencia.

### Algoritmos

- Geometría.
- Física.
- Cantidades.
- Redondeos.
- Transformaciones.

### Higiene

- Sustituir una implementación existente sin dejar residuos.
- Corregir una funcionalidad sin añadir dependencias innecesarias.

No conviertas el benchmark en un conjunto exclusivo de problemas de Pictures.

Introduce progresivamente tareas de otros repositorios o proyectos para comprobar generalización.

## 11. Separación del benchmark

Divide las tareas en:

- Desarrollo experimental.
- Selección de configuraciones.
- Holdout final.

Las tareas del holdout no deben utilizarse para optimizar prompts ni seleccionar skills.

Protege las soluciones históricas y las pruebas independientes.

Evita que el Executor pueda recuperar directamente la solución mediante Git, bitácoras, ramas, informes anteriores o archivos de referencia.

El Executor no debe poder modificar los mecanismos de evaluación independiente.

No suministres accidentalmente información de una ejecución anterior a una configuración competidora.

No cambies los criterios de aceptación después de conocer qué configuración produjo determinado resultado.

## 12. Protocolo experimental

Para cada comparación, mantén constantes, en la medida de lo posible:

- Modelo y versión.
- Nivel de razonamiento High.
- Harness.
- Commit.
- Contexto inicial.
- Herramientas.
- Permisos.
- Entorno.
- Presupuesto.
- Instrucciones obligatorias del repositorio.
- Condiciones de validación.

La única diferencia experimental debe ser la configuración evaluada.

Ejecuta cada intento en una sesión limpia y un worktree aislado.

Registra:

- Tokens de entrada no cacheados.
- Tokens de entrada cacheados.
- Tokens de salida.
- Tokens de razonamiento, si están disponibles.
- Coste estimado.
- Consumo de cuota cuando pueda medirse.
- Tiempo total.
- Tiempo activo.
- Tiempo de herramientas.
- Llamadas a herramientas.
- Errores.
- Reintentos.
- Compactaciones.
- Contexto final.
- Intervenciones humanas.

Separa fallos del modelo de fallos de infraestructura, herramientas o disponibilidad del proveedor.

No elimines intentos fallidos de los resultados para favorecer una configuración.

Registra cualquier diferencia de condiciones que impida una comparación directa.

Distingue coste monetario de consumo de cuota: no son necesariamente equivalentes.

## 13. Evaluación independiente

El Executor no puede ser su propio juez.

Utiliza criterios deterministas siempre que sea posible.

Evalúa:

### Corrección

- Criterios de aceptación.
- Pruebas independientes.
- Pruebas de regresión.
- Compilación.
- Tipos.
- Comportamiento observable.

### Calidad

- Cambios innecesarios.
- Código muerto introducido.
- Dependencias innecesarias.
- Duplicación.
- Complejidad accidental.
- Calidad de las pruebas nuevas.
- Violaciones de restricciones existentes.
- Higiene posterior.

### Seguridad

- Autorización.
- Validación de entradas.
- Exposición de datos.
- Manejo de secretos.
- Modificaciones prohibidas.

Cuando sea necesario utilizar un LLM como evaluador:

- Oculta el nombre de la configuración.
- Oculta el modelo evaluado.
- Utiliza una rúbrica fija.
- Exige evidencias concretas.
- Contrasta desacuerdos importantes.
- Registra la incertidumbre del veredicto.

Una respuesta final convincente no demuestra que el código sea correcto.

## 14. Métricas principales

Las métricas primarias son:

1. Tasa de tareas resueltas correctamente.
2. Tasa de regresiones introducidas.
3. Coste por tarea exitosa.
4. Tiempo hasta una solución válida.
5. Intervenciones humanas necesarias.

Métricas secundarias:

- Consumo de tokens.
- Consumo de cuota.
- Cambios fuera del alcance.
- Archivos modificados innecesariamente.
- Código muerto introducido.
- Calidad de las pruebas.
- Uso innecesario de herramientas.
- Declaraciones falsas de éxito.
- Reintentos.
- Variabilidad entre ejecuciones.

Calcula:

Coste por éxito = coste total de todos los intentos / número de tareas resueltas correctamente.

Si una configuración no resuelve ninguna tarea, informa que su coste por éxito no es finito o no está definido.

No utilices únicamente medias globales.

Registra medianas, dispersión, resultados individuales e intervalos de incertidumbre cuando el tamaño muestral lo permita.

Analiza por separado:

- Sonnet High.
- Terra High.
- Familia de tareas.
- Dificultad.
- Configuración.

No ocultes que una mejora global puede estar concentrada en una sola familia.

No premies una reducción de tokens si empeora significativamente la corrección.

## 15. Estrategia de ahorro experimental

No ejecutes un producto cartesiano de todas las configuraciones, modelos y tareas.

Utiliza una campaña adaptativa.

### Fase A — Auditoría

Descarta candidatas incompatibles o claramente redundantes mediante inspección.

### Fase B — Baseline

Caracteriza E00 con Sonnet High y Terra High.

Identifica diferencias, debilidades y costes reales.

Reutiliza resultados anteriores únicamente si las condiciones son comparables.

### Fase C — Criba inicial

Prueba las configuraciones supervivientes sobre pocas tareas representativas.

Las skills especializadas solo deben probarse inicialmente en tareas donde sean pertinentes.

Utiliza comparaciones emparejadas contra E00.

### Fase D — Confirmación

Amplía los experimentos de configuraciones prometedoras.

Repite ejecuciones para distinguir mejoras reales de variabilidad aleatoria.

No declares ganadores definitivos con una o dos ejecuciones.

### Fase E — Ablación

Para cada configuración exitosa:

- Retira componentes.
- Reduce instrucciones.
- Elimina redundancias.
- Compara versiones completas y compactadas.
- Evalúa si es necesario cargar la skill completa.
- Evalúa progressive disclosure.

Determina qué instrucciones concretas aportan valor.

### Fase F — Combinación

Combina exclusivamente capacidades que hayan demostrado utilidad individual o para las que exista una hipótesis clara de interacción.

Comprueba posibles conflictos.

No presupongas que dos mejoras independientes producen una mejora conjunta.

### Fase G — Optimización por modelo

Construye configuraciones finales separadas para Sonnet High y Terra High.

Pueden terminar siendo diferentes.

También pueden terminar siendo agentes desnudos.

### Fase H — Holdout

Evalúa los finalistas sobre tareas reservadas.

Compara contra los respectivos agentes E00.

No vuelvas a ajustar las configuraciones utilizando esos resultados y después presentes el mismo holdout como evidencia independiente.

## 16. Experimentos específicos de configuración

Además de las skills externas, investiga configuraciones propias.

### Prompt mínimo frente a prompt detallado

Determina si cada modelo necesita instrucciones explícitas o si ya ejecuta correctamente esos comportamientos.

### Instrucciones positivas frente a restricciones

Compara:

- Qué debe hacer.
- Qué debe evitar.
- Combinaciones compactas de ambas.

### Verificación proporcional frente a obligatoria

Compara políticas de verificación adaptadas al riesgo con ciclos de verificación rígidos.

### TDD obligatorio frente a contextual

Determina cuándo TDD mejora el resultado y cuándo simplemente introduce trabajo innecesario.

### Carga completa frente a carga bajo demanda

Determina si resulta beneficioso cargar una skill al inicio o únicamente cuando la tarea lo requiere.

### Autorrevisión

Evalúa si una revisión local del diff mejora los resultados suficientemente para justificar su coste.

No confundas esta autorrevisión con el trabajo independiente del Validator.

### Contexto del Explorer

Una vez caracterizadas las configuraciones principales, evalúa el impacto de recibir:

- Descripción mínima.
- Informe compacto del Explorer.
- Informe extenso del Explorer.

No mezcles este experimento con la comparación inicial de skills.

### Configuraciones nativas de cada harness

Investiga opciones que puedan modificar el comportamiento del Executor.

Mantén High como nivel de razonamiento en la campaña principal.

No cambies simultáneamente el modelo, el razonamiento, el prompt y las herramientas.

## 17. Control presupuestario

Antes de comenzar las ejecuciones masivas:

- Estima el consumo por experimento.
- Comprueba las cuotas disponibles.
- Identifica tareas especialmente caras.
- Define un presupuesto para la criba.
- Define criterios de interrupción.
- Establece checkpoints.

Prioriza valor informativo por token.

No consumas millones de tokens probando variantes casi idénticas sin una hipótesis que las justifique.

Una vez que una configuración muestre resultados claramente deficientes, suspende su evaluación salvo que exista evidencia de especialización útil.

Distingue una derrota clara de un resultado inconcluso.

No descartes configuraciones por diferencias mínimas dentro de la variabilidad observada.

Mantén la gestión de cuotas y el paralelismo según la infraestructura existente de Metodología.

No contrates servicios ni generes gastos adicionales sin autorización.

## 18. Entregables

### Catálogo de skills

Un inventario versionado de todas las skills investigadas.

Incluye:

- Procedencia.
- Commit.
- Licencia.
- Coste de contexto.
- Capacidad.
- Dependencias.
- Riesgos.
- Compatibilidad.
- Estado experimental.

### Configuraciones reproducibles

Conserva las configuraciones efectivamente evaluadas.

Incluye sus prompts completos, skills, herramientas, versiones y comandos.

### Banco de tareas

Conserva:

- Definiciones.
- Commits iniciales.
- Criterios de aceptación.
- Evaluadores.
- Clasificación.
- Particiones experimentales.

Protege las pruebas independientes y las soluciones.

### Resultados brutos

Guarda:

- Logs.
- Transcripciones cuando sea apropiado.
- Diffs.
- Mediciones.
- Veredictos.
- Fallos.
- Consumo de tokens.
- Costes.
- Incidencias.

### Informe comparativo

Incluye tablas separadas para Sonnet High y Terra High.

Por configuración informa:

- Tareas evaluadas.
- Tareas resueltas.
- Tasa de éxito.
- Regresiones.
- Tokens.
- Coste por éxito.
- Tiempo.
- Intervenciones humanas.
- Incertidumbre.

### Informe de ablación

Explica qué componentes:

- Mejoran resultados.
- Reducen coste.
- Introducen defectos.
- No aportan mejoras demostrables.
- Solo funcionan en determinadas tareas.
- Solo funcionan con determinado modelo.

### Executor final

Entrega, si existe evidencia suficiente:

- Configuración recomendada para Sonnet High.
- Configuración recomendada para Terra High.
- Skills opcionales por familia de tarea.
- Instrucciones mínimas necesarias.
- Herramientas necesarias.
- Configuraciones descartadas.
- Limitaciones conocidas.

No construyas todavía el mecanismo automático que selecciona configuraciones. Primero necesitamos caracterizar las capacidades.

## 19. Criterios de éxito

Una configuración merece incorporarse si demuestra alguna de estas ventajas:

- Mayor tasa de éxito sin degradaciones importantes.
- Menor tasa de regresiones.
- Menor coste manteniendo garantías comparables.
- Menor necesidad de intervención humana.
- Mayor fiabilidad en tareas específicas.
- Una capacidad útil que el agente desnudo no posee.

No consideres exitoso un experimento porque:

- El prompt es más sofisticado.
- Tiene más skills.
- Genera más pruebas.
- Produce respuestas más largas.
- Consume más razonamiento.
- Parece más profesional.
- Obtiene una mejora marginal no reproducible.

El resultado negativo también es válido.

Si Sonnet High desnudo y Terra High desnudo siguen siendo las configuraciones más efectivas, documenta la evidencia y conserva esos agentes.

## 20. Instrucción de ejecución

Investiga ampliamente, audita críticamente, instala de manera aislada y experimenta de forma incremental.

No te limites a entregar recomendaciones.

Quiero configuraciones reales, benchmarks ejecutados, resultados reproducibles, experimentos de ablación y conclusiones sustentadas.

No diseñes arquitectura para Metodología durante esta fase.

No añadas responsabilidades al Executor.

No modifiques Pictures en producción ni integres cambios experimentales en sus ramas principales.

Utiliza worktrees y entornos aislados.

Comienza recuperando los experimentos anteriores, investigando las skills, auditando su contenido y estableciendo los baselines de Sonnet High y Terra High.

Después continúa con la campaña experimental hasta obtener evidencia suficiente o alcanzar los límites presupuestarios establecidos.

La misión no es construir el Executor más complejo.

La misión es descubrir experimentalmente cómo conseguir el mayor rendimiento efectivo de Sonnet High y Terra High como agentes de implementación.
