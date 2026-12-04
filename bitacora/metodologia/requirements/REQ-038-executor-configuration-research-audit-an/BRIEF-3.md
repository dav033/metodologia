# Owner brief addendum 2 (verbatim, 2026-12-03, session 4cb8a5ce)

---

# Ampliación experimental — Especialización operativa de Sonnet y Terra

Continúa la campaña actual y conserva todas las instrucciones de D-311.

No interrumpas las ejecuciones en curso.

Ampliamos el objetivo de la investigación: además de optimizar las configuraciones del Executor, queremos descubrir las fortalezas, debilidades y ámbitos de especialización de Sonnet High y Terra High.

El resultado debe servir posteriormente como evidencia para el Decision Engine de Metodología.

## 1. Caracterización de las tareas

Clasifica todas las tareas existentes mediante dimensiones independientes:

- Complejidad de razonamiento.
- Complejidad de implementación.
- Ambigüedad de requisitos.
- Necesidad de exploración.
- Cantidad de contexto necesario.
- Amplitud del cambio.
- Número de subsistemas afectados.
- Necesidad de conocimientos especializados.
- Dificultad de verificación.
- Riesgo de regresión.
- Grado de autonomía necesario.

No utilices exclusivamente el número de archivos o líneas modificadas como indicador de dificultad.

Clasifica las tareas antes de conocer los resultados de las configuraciones nuevas, evitando ajustar retrospectivamente las categorías para favorecer un modelo.

## 2. Familias de capacidades

Investiga experimentalmente el rendimiento de ambos modelos en:

A. Implementación mecánica
- Cambios repetitivos.
- Migraciones controladas.
- Adaptaciones de interfaces.
- Aplicación de patrones existentes.
- Modificaciones extensas con poca incertidumbre.

B. Implementación funcional
- Funcionalidades pequeñas.
- Reglas comerciales.
- Modificaciones backend.
- Cambios frontend con diseño proporcionado.
- Persistencia y serialización.

C. Razonamiento algorítmico
- Geometría.
- Física.
- Matemáticas.
- Transformaciones.
- Casos límite.
- Algoritmos con invariantes.

D. Debugging
- Errores con causa conocida.
- Errores con causa desconocida.
- Defectos intermitentes.
- Problemas de concurrencia.
- Contaminación de estado.
- Regresiones con efectos indirectos.

E. Refactorización controlada
- Extracción de responsabilidades.
- Eliminación de código muerto.
- Sustitución de implementaciones.
- Simplificación sin modificar comportamiento.

No incluir decisiones de arquitectura general.

F. Testing
- Generación de regresiones.
- Detección de casos límite.
- Calidad de aserciones.
- Pruebas de propiedades.
- Capacidad de detectar defectos sembrados.

G. Integración
- Contratos entre servicios.
- Manejo de errores.
- Operaciones transaccionales.
- Cambios transversales bajo especificaciones existentes.

H. Recuperación
- Detección de errores propios.
- Corrección después de una prueba fallida.
- Cambio de estrategia.
- Capacidad de abandonar hipótesis incorrectas.
- Recuperación después de recibir feedback externo.

## 3. Comparaciones emparejadas

Compara Sonnet High y Terra High sobre exactamente las mismas tareas y criterios de aceptación.

Utiliza inicialmente:

- Sonnet Naked.
- Terra Naked.
- Sonnet E01.
- Terra E01.
- Ponytail en ambos modelos.
- Otras configuraciones únicamente cuando hayan demostrado valor o exista una hipótesis concreta.

Las configuraciones óptimas pueden diferir por modelo y familia.

No conviertas esta ampliación en otro producto cartesiano masivo.

Reutiliza resultados anteriores cuando sean comparables.

## 4. Profundizar en ex-03

La tarea ex-03 es especialmente informativa porque Terra desnudo falló y E01 consiguió resolverla.

Investiga:

- Causa concreta del fallo original.
- Diferencias entre las soluciones.
- Información encontrada por cada modelo.
- Estrategias empleadas.
- Hipótesis incorrectas.
- Diferencias en herramientas.
- Errores de implementación.
- Capacidad de autocorrección.
- Verificaciones realizadas.
- Instrucciones de E01 que pudieron influir.

Repite de manera controlada las configuraciones Naked y E01 de ambos modelos.

Realiza inicialmente entre tres y cinco repeticiones cuando el presupuesto lo permita.

Utiliza máquina con poca carga y ejecuciones independientes.

Determina si la mejora de Terra con E01 es reproducible o compatible con variabilidad aleatoria.

No generalices una conclusión sobre ex-03 a toda una familia de tareas sin evaluar otros casos.

## 5. Encontrar fortalezas reales de Terra

No centres la investigación exclusivamente en las tareas que Terra falla.

Busca activamente situaciones donde Terra:

- Resuelva problemas que Sonnet no resuelve.
- Introduzca menos regresiones.
- Sea más preciso.
- Consuma menos recursos.
- Requiera menos intervenciones humanas.
- Produzca cambios más pequeños.
- Respete mejor determinadas restricciones.
- Genere mejores soluciones.
- Mantenga mejor el contexto durante tareas largas.

Distingue:

- Superioridad en calidad.
- Equivalencia funcional con menor coste.
- Mayor fiabilidad.
- Especialización por familia.
- Ventajas atribuibles al harness.

No presupongas que Terra es simplemente una alternativa económica inferior.

## 6. Encontrar fortalezas reales de Sonnet

Investiga dónde el coste adicional de Sonnet está justificado.

Determina si destaca especialmente en:

- Ambigüedad.
- Razonamiento algorítmico.
- Diagnóstico indirecto.
- Implementación compleja.
- Resolución autónoma.
- Recuperación de fallos.
- Tareas con pocas indicaciones.
- Contextos grandes.
- Seguimiento simultáneo de restricciones.
- Comprensión de reglas comerciales complejas.

Busca también evidencia contraria.

No atribuyas a Sonnet capacidades superiores sin resultados observables.

## 7. Curvas de dificultad

Selecciona algunas familias y construye variantes de dificultad creciente.

Mantén el problema central, modificando únicamente una dimensión cuando sea posible.

Por ejemplo:

- Información completa frente a información parcial.
- Un caso límite frente a múltiples casos límite.
- Defecto localizado frente a defecto indirecto.
- Un subsistema frente a varios consumidores.
- Criterios de aceptación explícitos frente a requisitos parcialmente ambiguos.

Comprueba dónde comienza a degradarse cada modelo.

Registra:

- Tasa de éxito.
- Coste.
- Tiempo.
- Intervenciones.
- Regresiones.
- Consumo de contexto.
- Variabilidad.

No utilices estas variantes relacionadas como observaciones estadísticamente independientes sin advertirlo.

## 8. Experimentos de recuperación y escalamiento

Una vez obtenidos suficientes resultados individuales, investiga estrategias secuenciales:

S0: Sonnet desde el principio.

T0: Terra desde el principio.

T1: Terra con un segundo intento independiente.

T2: Terra con feedback concreto de las pruebas fallidas.

T3: Terra inicialmente y escalamiento posterior a Sonnet desde el estado limpio.

T4: Terra inicialmente y Sonnet continuando sobre su trabajo previo.

Compara estrategias incluyendo el coste completo de los intentos fallidos, feedback, contexto transferido, validación y recuperación.

Investiga si continuar sobre código incorrecto de Terra perjudica a Sonnet frente a comenzar desde un estado limpio.

No implementes todavía un mecanismo automático de escalamiento.

Solo necesitamos evidencia experimental.

## 9. Coste efectivo

Para cada familia de tareas, calcula:

- Coste por intento.
- Coste por éxito.
- Tiempo por éxito.
- Coste de recuperación.
- Coste de validación.
- Coste de intervención humana, cuando pueda medirse.
- Consumo de cuota.

Determina cuándo resulta más económico utilizar directamente Sonnet y cuándo compensa intentar primero Terra.

Separa los costes monetarios estimados de los límites reales de suscripción.

No utilices exclusivamente el precio nominal por millón de tokens.

## 10. Identificar señales previas a la ejecución

El Decision Engine no conocerá el resultado futuro de una tarea cuando tenga que asignar un modelo.

Por tanto, identifica características observables antes de ejecutarla:

- Tipo de intervención.
- Calidad de la especificación.
- Ambigüedad.
- Complejidad del dominio.
- Dependencias involucradas.
- Disponibilidad de pruebas.
- Calidad del informe del Explorer.
- Necesidad de razonamiento.
- Reversibilidad.
- Riesgo.

Distingue estas señales de las observadas únicamente durante o después de la ejecución.

Investiga también señales tempranas de posible fracaso:

- Repetición de operaciones.
- Falta de progreso verificable.
- Crecimiento innecesario del contexto.
- Errores reiterados.
- Verificaciones fallidas sin cambios efectivos.
- Desviación del objetivo.

No establezcas límites arbitrarios sin evidencia.

## 11. Generalización

No extraigas todas las conclusiones de una única tarea ni exclusivamente de Pictures.

Introduce problemas de otros repositorios cuando sea posible.

Incluye tareas nuevas y reservadas que no hayan participado en la optimización de configuraciones.

Verifica si las fortalezas observadas se mantienen fuera del dominio original.

Distingue las diferencias atribuibles al modelo de las atribuibles al harness. Si no pueden aislarse, describe los resultados como rendimiento del agente completo.

## 12. Entregables adicionales

Genera:

- task-taxonomy.json
- model-capability-matrix.csv
- model-specialization.md
- difficulty-curves.md
- escalation-experiments.md
- routing-hypotheses.md

La matriz de capacidades debe incluir:

- Familia.
- Dificultad.
- Modelo.
- Configuración.
- Número de tareas distintas.
- Número de ejecuciones.
- Tasa de éxito.
- Regresiones.
- Coste por éxito.
- Tiempo por éxito.
- Intervenciones.
- Incertidumbre.
- Evidencia favorable y desfavorable.

Para cada familia, clasifica el resultado como:

- Preferencia demostrada por Sonnet.
- Preferencia demostrada por Terra.
- Equivalencia dentro de un margen previamente definido.
- Dependiente de configuración.
- Evidencia insuficiente.

No confundas ausencia de diferencias significativas con equivalencia demostrada.

## 13. Prioridades de ejecución

Primero termina las celdas actualmente planificadas.

Después:

1. Analiza transcripciones y resultados existentes.
2. Identifica familias insuficientemente representadas.
3. Confirma los resultados de ex-03.
4. Confirma las configuraciones prometedoras.
5. Introduce tareas que discriminen capacidades.
6. Investiga fortalezas de ambos modelos.
7. Evalúa estrategias de escalamiento si queda presupuesto.
8. Comprueba generalización sobre tareas reservadas.

No repitas sistemáticamente todas las configuraciones en todas las tareas.

Protege el presupuesto autorizado y prioriza los experimentos con mayor valor informativo.

No diseñes el orquestador durante esta fase.

El objetivo final es descubrir qué modelo utilizar, para qué trabajo, bajo qué configuración y con qué coste esperado.

Quiero evidencia que permita tomar decisiones, no un ranking general de modelos.
