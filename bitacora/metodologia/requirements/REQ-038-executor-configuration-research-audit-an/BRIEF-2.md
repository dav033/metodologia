# Owner brief addendum (verbatim, 2026-12-03, session 4cb8a5ce)

---

# Ampliación de instrumentación experimental — Executor

Continúa con la campaña experimental actual. No interrumpas las ejecuciones ni repitas benchmarks exclusivamente para obtener estas métricas si pueden recuperarse de los logs existentes.

Además de evaluar las configuraciones, necesitamos caracterizar las diferencias de comportamiento entre Sonnet High y Terra High.

## 1. Métricas absolutas por ejecución

No informes únicamente porcentajes respecto al agente desnudo.

Registra:

- Modelo y versión exacta.
- Configuración y tarea.
- Resultado y veredicto.
- Coste absoluto en USD.
- Tokens de entrada no cacheados.
- Tokens de lectura y escritura de caché.
- Tokens de salida.
- Tokens de razonamiento, si el proveedor los expone.
- Tiempo total de ejecución.
- Tiempo dedicado al modelo.
- Tiempo dedicado a herramientas.
- Tiempo de espera externo.
- Consumo de cuota, si está disponible.
- Número de compactaciones.
- Intervenciones humanas.

Distingue métricas directamente medidas de métricas estimadas. Si un proveedor no expone determinada información, registra N/D; no inventes equivalencias.

## 2. Comportamiento del agente

Extrae de las transcripciones:

- Número total de llamadas a herramientas.
- Llamadas agrupadas por herramienta.
- Archivos únicos leídos.
- Lecturas repetidas.
- Archivos modificados.
- Número de operaciones de edición.
- Comandos ejecutados.
- Ejecuciones de pruebas.
- Ejecuciones de lint, compilación y tipos.
- Verificaciones repetidas.
- Intentos fallidos de herramientas.
- Cambios de estrategia.
- Correcciones de errores propios.
- Reversiones de cambios.
- Exploración fuera del alcance.
- Líneas añadidas y eliminadas.
- Tamaño del diff final.
- Pruebas nuevas o modificadas.

## 3. Anatomía temporal de cada ejecución

Divide cada ejecución, cuando la evidencia lo permita, en:

- Comprensión inicial.
- Exploración.
- Preparación.
- Implementación.
- Debugging.
- Testing.
- Verificación.
- Limpieza.
- Entrega.

Registra especialmente:

- Tiempo hasta la primera edición efectiva.
- Tiempo entre primera y última edición.
- Tiempo desde la última edición hasta finalizar.
- Tiempo consumido en comprobaciones repetidas.
- Tiempo de ejecución de herramientas.
- Tiempo bloqueado por infraestructura.

Si las fases se intercalan, contabiliza sus duraciones acumuladas sin duplicar tiempos.

## 4. Efecto concreto de las skills

Para cada configuración, compara su comportamiento con el agente desnudo del mismo modelo y tarea.

Determina si la skill:

- Reduce exploración innecesaria.
- Aumenta deliberación.
- Reduce modificaciones innecesarias.
- Incrementa ciclos de testing.
- Reduce errores durante la implementación.
- Aumenta verificaciones redundantes.
- Mejora la calidad del resultado.
- Reduce o amplía el alcance.
- Provoca sobreingeniería.
- Introduce trabajo que el agente desnudo no realizaba.
- Ayuda a resolver tareas que el agente desnudo no podía resolver.

Distingue entre obedecer formalmente una skill y obtener un beneficio real gracias a ella.

Incluye ejemplos concretos extraídos de las transcripciones, con referencias a los logs.

## 5. Hipótesis que queremos contrastar

Actualmente tenemos las siguientes hipótesis provisionales:

H1. Sonnet incorpora instrucciones procedimentales con menor incremento de trabajo que Terra.

H2. Terra tiende a amplificar las instrucciones adicionales mediante más deliberación, herramientas o verificaciones.

H3. Las instrucciones restrictivas y orientadas a simplicidad pueden beneficiar a ambos modelos más que los procedimientos obligatorios.

H4. Terra puede beneficiarse de skills especializadas en tareas difíciles, aunque estas lo penalicen en tareas sencillas.

H5. Parte de las diferencias temporales se debe a contención de recursos y no al comportamiento de los modelos.

No busques confirmar estas hipótesis. Busca evidencia tanto a favor como en contra.

Clasifica cada una como respaldada, contradicha o inconclusa.

## 6. Comparación directa Sonnet vs. Terra

Además de comparar cada modelo contra su propio baseline, compara ambos modelos en términos absolutos bajo condiciones equivalentes.

Necesitamos saber:

- Qué modelo resuelve más tareas.
- Qué modelo resulta más económico.
- Qué modelo termina antes.
- Qué modelo explora más.
- Qué modelo modifica más código.
- Qué modelo necesita más reintentos.
- Qué modelo genera mejores garantías.
- Qué modelo introduce más regresiones.
- Qué modelo necesita mayor supervisión.
- Qué modelo responde mejor a instrucciones adicionales.
- En qué familias de tareas destaca cada uno.

No confundas una mejora relativa respecto al baseline con superioridad absoluta frente al otro modelo.

## 7. Análisis de fallos

Para las tareas no resueltas, identifica la causa observable:

- Comprensión incorrecta del requisito.
- Contexto insuficiente.
- Exploración deficiente.
- Error de razonamiento.
- Error de implementación.
- Incapacidad de corregir un fallo.
- Verificación insuficiente.
- Agotamiento de presupuesto.
- Abandono prematuro.
- Sobreingeniería.
- Infracción de restricciones.
- Problema de herramientas o infraestructura.

No atribuyas automáticamente los fallos a limitaciones cognitivas del modelo.

Presta especial atención a ex-03, donde Terra desnudo falló.

## 8. Control de factores externos

Registra:

- Ejecuciones simultáneas.
- Carga de CPU.
- Presión de memoria.
- Contención de disco.
- Incidencias de proveedores.
- Esperas por cuota.
- Errores de red.
- Diferencias de configuración del harness.

No extraigas conclusiones fuertes sobre velocidad a partir de ejecuciones realizadas bajo condiciones computacionales distintas.

## 9. Entregables adicionales

Genera:

- executor-telemetry.jsonl: métricas individuales.
- executor-comparison.csv: comparaciones absolutas y relativas.
- model-behavior.md: caracterización de Sonnet y Terra.
- skill-impact.md: efectos observados de cada skill.
- failure-analysis.md: clasificación de fallos.
- hypotheses.md: evidencia favorable y desfavorable para cada hipótesis.

Conserva los logs brutos para análisis posteriores.

Añade al informe final una sección específica sobre cómo configurar y utilizar óptimamente cada modelo como Executor.

No construyas una infraestructura de telemetría innecesariamente compleja. Reutiliza los logs y mecanismos existentes.

Prioriza completar la campaña experimental dentro del presupuesto autorizado.

El objetivo adicional es comprender a los modelos, no solamente clasificarlos en una tabla de resultados.
