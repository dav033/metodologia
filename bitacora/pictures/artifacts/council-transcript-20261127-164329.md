# Consejo sobre la salida nacional de Pictures

2026-11-27T16:43-05:00

El relevo recuperó dos dictámenes de Claude y completó los tres sin respuesta en Codex. Cinco subagentes distintos hicieron la revisión ciega en tandas por el límite de concurrencia. El expediente se refiere al estado documentado el 27 de noviembre de 2026.

## Pedido original

> utiliza la skill llm council, ignora el uso de 5 horas, mandale al oh poderoso consejo que me diga si la salida nacional de pictures a nievel nacional es viable

## Planteamiento entregado al consejo

¿Es viable la salida en vivo NACIONAL (Colombia) de Pictures / "Customer Journey" de Sempertex el 12 de enero de 2027, tal como está planteada? Si no tal cual, ¿en qué forma sí?
Hoy es viernes 27 de noviembre de 2026. La pregunta la hace David, "Desarrollador de IA" del proyecto.

## El plan oficial (deck de 14 diapositivas, dirección: Diana Canchila, 23-nov)
- Plataforma de IA para inspirar, diseñar, cotizar y comprar decoraciones con globos Sempertex. Embebida en sempertex.com, canal propio, modelo de suscripción.
- Diferenciador declarado: "Conteo de globos: calcula de forma automática y precisa la cantidad de globos por diseño"; "otras opciones del mercado no lo tienen" (el deck no lo demuestra con datos).
- Planes: Free (generación de imágenes con IA, colores, paleta, calculadora de gastos básica, WhatsApp, landing, perfil con proyectos/cotizaciones/calendario); Plus (+ adaptar entorno, conteo de globos y lista de referencias, cotización externa); Premium (+ diseño 3D completo, hoja de ensamble, IA asistida, cotización personalizada). Módulos 7-8 son administración interna.
- Fechas: Lista y compra con Shopify Colombia 27-nov (hoy); Diseño IA y Contacto 4-dic; Conteo, Calculadora y 3D 23-dic; Entrenamiento IA y Landing (registro, planes) 31-dic; salida en vivo 12-ene-2027.
- Entrenamiento IA: >=3.000 imágenes, 5-10 personas prestadas de operación, 1 a 1,5 meses desde la semana del 23-nov, calidad supervisada por Educación.
- UX/UI: el propio deck dice que "la experiencia actual aún presenta dificultades de navegación y uso"; pide diseñador gráfico y diseñador web/UX.
- Equipo: líder técnico (William), David (IA), un desarrollador de sistemas, un diseñador web, apoyo externo; líder y apoyo de entrenamiento; comercial como consulta.
- Además: versión internacional vía distribuidores (diagnóstico dic, app Shopify 29-ene-2027) y demo en feria de Núremberg con la versión completa.
- El deck NO menciona: precios, pasarela de pagos / cobro de suscripciones, límites del plan Free, costo de IA por usuario, presupuesto, métricas de éxito, usuarios esperados, soporte, criterios go/no-go, beta con usuarios externos, pruebas de carga, privacidad.

## Estado técnico real (bitácora del proyecto, 26-27 nov)
- Avance estimado (revisión del deck contra el código, estimación de un agente, no medición): ~65 % de la funcionalidad de la plataforma (módulos 1-8), ~50-55 % del alcance del lanzamiento nacional, ~40 % contando internacional.
- Brechas principales: suscripciones/planes (la página de planes se retiró; un requisito anterior con precios Free / 20k / 45k COP quedó descartado el 27-oct), calendario de usuario, carrito Shopify real (en esa revisión: simulado, flags apagados; hubo trabajo posterior de carrito web y pedidos), landing, precisión del conteo (error medio MAPE ~25-30 % en fotos; 34 % de los globos con color equivocado), UX/UI y entrenamiento apenas empezando.
- Conteo: en columnas/arcos clásicos simples las lecturas "exactas" son buenas pero no universales (columnas 78 %, arcos 54 % en una medición del 12-nov). El modelo entrenado a diario cuenta anillos, no globos; ninguna foto real de decoración orgánica tiene un total verificado. 12,7-18,3 s por foto. Había ~614 ejemplos de anillos confirmados el 23-nov (otro conjunto distinto de la meta de 3.000 o parte de ella: no consta).
- Hay mucho construido y funcionando en producción: taller 3D, asistente guiado con cotización determinista, bot de WhatsApp con calculadora, carrito/pedidos, directorio de distribuidores, cuentas y roles, gasto de IA por usuario, pool de decoraciones, despliegue en customer.sempertex.com (servidor Windows de la empresa).
- Incidentes recientes: HOY 14:30-14:45 caída de producción por falta de memoria: el servicio de conteo creció a 7 GB en un VPS de 16 GB sin swap compartido con la web, FastAPI, Postgres, bot, etc. (se limitó a 4 GB). 26-nov: tope de gasto mensual de Gemini agotado en las claves; 24-nov: créditos prepago de Gemini agotados. 10-nov: saldo de fal.ai (imágenes) agotado en producción. La clave nueva de Gemini aún faltaba ponerla en el servidor de la empresa.
- Arquitectura en transición: la producción real (customer.sempertex.com, IIS) depende de BD y servicios en un VPS; migraciones pendientes (WhatsApp a FastAPI, quitar Supabase, mover lógica de Next a backend). La inspección de hoy no verificó restauración de backups ni capacidad/carga. Sí se hacen backups antes de migraciones.
- Costos conocidos: imagen fotográfica ~US$0,08 (FLUX Kontext); Gemini flash 3.6/3.8 US$0,75/3,75 por millón de tokens, se duplica el 2027-01-01.
- Pendientes abiertos: textos legales (P-206) y pruebas en celulares reales (teclados Android, iOS Safari) en el chat. El motor 3D orgánico fue rechazado hoy por un auditor interno en todas sus afirmaciones visuales (fase 3 = 0/11).
- Estilo de trabajo: desarrollo muy rápido, principalmente David con muchos agentes de IA en paralelo; varios requisitos grandes cancelados o pausados en octubre; el piloto previsto para usuarios reales a principios de noviembre se integró a mano.

## Calendario
Del 30-nov al 11-ene hay unos 27 días hábiles en Colombia (festivos 8-dic, 25-dic, 1-ene, 11-ene), con diciembre de por medio. El 12-ene es el día siguiente a un festivo.

## Qué está en juego
Reputación de la marca Sempertex ante clientes, decoradores y distribuidores; una promesa pública ("conteo preciso") y cobro de suscripciones.

## Dictámenes independientes

### Contrario

**No es viable tal como está planteada.** El fallo fatal no es el 65 % de avance: **van a cobrar por algo que hoy no se puede cobrar ni garantizar.** El deck no menciona pasarela ni precios, la página de planes se retiró y la landing con registro y planes vence el 31-dic. Quedan unos 27 días hábiles.

El «conteo preciso», su diferenciador, tiene un MAPE de ~25-30 % y falla el color en el 34 % de los globos. El modelo entrenado cuenta anillos y ninguna foto orgánica real tiene un total verificado. Sin esa referencia no pueden demostrar la precisión en orgánicas. Tener 3.000 imágenes no garantiza arreglarlo, y el entrenamiento puede acabar encima del lanzamiento. Un decorador que compre con esa lista tendrá faltantes o sobrantes, y culpará a Sempertex.

La operación también es frágil: hoy cayó producción por memoria, hubo saldos o topes de IA agotados tres veces en noviembre y no se verificaron restauración ni carga. El 1-ene se duplica el precio de Gemini. ¿Cuánto cuesta un usuario Free y qué lo frena? ¿Quién responde si David falta o producción cae un festivo? ¿Quién puede decir «no salimos»? No hay criterios para hacerlo.

**Forma viable:** el 12-ene, solo una beta gratuita, por invitación, con cupos y límites de gasto. Sin suscripciones, sin promesa de conteo y sin vender el 3D orgánico, cuya fase visual fue rechazada 0/11. El conteo quedaría oculto o como «estimación para revisar», incluso en columnas y arcos. Incluyan compra solo si Shopify pasa pruebas reales de extremo a extremo. Antes exijan textos legales, prueba en celulares, restauración y carga, alertas de saldo y responsable de guardia. Si Dirección insiste en «nacional y de pago», cambien la fecha. Fijen la nueva solo con precisión medida y cobro funcionando.

### Primeros principios

**¿Es viable?** Tal como está planteado, no. Además, creo que la pregunta está mal hecha. El 12 de enero no es el objetivo. El objetivo es que Sempertex demuestre que alguien puede pasar de una idea a comprar sus globos sin que la marca quede mal, y averiguar si pagarían por ayuda adicional.

El plan junta cuatro apuestas distintas: inspirar y vender, medir con precisión, vender suscripciones y diseñar en 3D. Solo la primera tiene que ocurrir para aprender algo.

La promesa de conteo "automática y precisa" no se sostiene hoy: MAPE de ~25-30 %, 34 % de globos con color equivocado y ningún total orgánico verificado. Quien compre según ese número puede quedarse corto en un evento. Llegar a 3.000 imágenes no garantiza que se arregle: el modelo diario cuenta anillos, no globos. Tampoco se puede cobrar con suscripciones, precios y cobro sin resolver.

**Forma viable el 12 de enero:**

- Gratis y en beta declarada, sin planes pagos.
- Recorrido: inspiración, asistente con cotización determinista, WhatsApp y distribuidor o carrito. El carrito entra solo si una compra real funciona de punta a punta.
- Conteo calculado a partir del diseño estructurado. Desde fotos, solo como estimación editable y experimental, o apagado. No se vende como diferenciador.
- 3D e imágenes con IA solo si no ponen en riesgo ese recorrido, y con límites de gasto por usuario.
- Condiciones para salir: memoria aislada, saldos y topes de IA con alertas, restauración probada, prueba de carga, textos legales y celulares reales.
- Medir diseños completados, cotizaciones, pedidos y correcciones al conteo.

Decídanlo con dirección ahora: cambiar la promesa en diciembre cuesta mucho menos que incumplirla en enero. Suscripciones y precisión deben tener fecha ligada a evidencia, no al calendario.

### Expansionista

**El 12 de enero sí puede abrir un canal comercial para Sempertex en Colombia.** La oportunidad es convertir una idea de decoración en una lista de referencias Sempertex y en una compra rastreable. El catálogo, la cotización, WhatsApp y la red de distribuidores dan a Pictures una ventaja de distribución desde el primer día. Cada pedido confirmado revela qué diseños, colores y formatos generan demanda. Esa información puede mejorar las plantillas, el surtido y la atención de los distribuidores.

Abriría una beta gratuita, por invitación, con decoradores y distribuidores de varias ciudades. La experiencia inicial sería elegir una plantilla o diseñar una estructura validada, obtener una lista de materiales y enviarla por WhatsApp a un distribuidor que pueda confirmar disponibilidad y pedido. Usaría generación de imágenes con cupos como puerta de entrada. Reservaría las suscripciones y el conteo de fotos orgánicas para cuando exista evidencia de uso recurrente y precisión, respectivamente.

La condición para abrir el 12 es demostrar antes que clientes externos completan ese recorrido en Android y iPhone y que el distribuidor puede confirmar la compra con el mismo identificador. Mediría pedidos confirmados por cada 100 cotizaciones, tiempo hasta la confirmación y costo variable por pedido. Comercial y Operaciones deben acordar el volumen y el costo que pueden atender antes de ampliar los cupos. Si la prueba genera ventas repetibles, Sempertex gana un canal que puede crecer ciudad a ciudad y un caso comercial concreto para mostrar en Núremberg.

### Observador externo

El 12 de enero abriría una beta por invitación en Colombia. Desde fuera, la pregunta que me haría como cliente es sencilla: «¿Puedo salir de aquí con los globos correctos para mi evento y saber cuánto me cuestan?». El recorrido del deck promete que sí, pero el expediente deja dos saltos sin validar: de la foto a una lista de materiales fiable, y de la cotización a un pedido real.

El error medio de conteo de 25–30 % en fotos ya es material para alguien que compra con fecha y presupuesto fijos. Incluso un total acertado sirve de poco si los colores o las referencias están mal. Además, si la interfaz parece ofrecer una compra y al final deriva al cliente a un distribuidor, la confianza depende de que esa transición se explique desde el principio y termine con una respuesta concreta.

La beta debería ofrecer un recorrido fácil de entender desde el celular: elegir una decoración compatible, adaptarla, recibir una lista revisable y conseguir una cotización o hacer un pedido, según el canal disponible. Probaría el recorrido con decoradores nuevos en la plataforma, sin acompañamiento del equipo de producto. Les pediría explicar qué recibirán y comprobaría si pueden obtener referencias, cantidades y precio final. Registraría dónde se atascan y si el canal cumple lo prometido. Abriría el acceso nacional cuando ese recorrido se sostenga con usuarios reales y la promesa pública coincida con lo que efectivamente reciben.

### Ejecutor

El 12 de enero es viable para un piloto gratuito por invitación, con cupos y cobertura comercial confirmada. La salida nacional con Free, Plus y Premium requiere una fecha nueva. Al corte del 27 de noviembre todavía hay que demostrar el cierre real del pedido, la estabilidad del servicio bajo carga y la capacidad de atender incidencias. Cada uno puede bloquear el recorrido por sí solo.

Congelaría un único flujo móvil: elegir una plantilla, obtener una lista y una cotización de catálogo, y entregar la solicitud a un distribuidor participante por WhatsApp. La promesa pública sería «arma y cotiza tu decoración». El alcance del piloto deja para después las suscripciones, el conteo de fotos, el 3D avanzado y la integración internacional.

Antes de abrir cupos, exigiría tres comprobaciones:

- **Compra.** Cada zona anunciada completa un pedido real de prueba, desde la cotización hasta la confirmación de referencias, precio y disponibilidad por el distribuidor.
- **Operación.** El recorrido funciona en iOS Safari y Android. Una prueba a la concurrencia prevista del piloto mantiene operativa la cotización ante agotamiento de cuota de IA. El equipo ensaya restauración y reversión, y asigna cobertura de soporte.
- **Experiencia.** Usuarios externos completan el flujo en su propio teléfono. Se registran abandonos, solicitudes confirmadas y contactos de soporte con sus denominadores. El cupo se fija según la capacidad demostrada y Comercial aprueba privacidad, cobertura y la promesa pública.

El lunes 30 de noviembre sentaría a Producto, Ingeniería y Comercial frente al mismo teléfono para ejecutar de punta a punta el primer pedido real y asignar responsable y fecha a cada bloqueo observado. Si alguna comprobación sigue abierta el 8 de enero, el 12 se usa para demostración y lista de espera.

## Revisión ciega

Correspondencia revelada al cerrar la ronda. A = Ejecutor, B = Primeros principios, C = Expansionista, D = Contrario, E = Observador externo.

### Revisión 1

1. **A es la más fuerte.** Convierte el diagnóstico en una decisión operativa. Define un solo recorrido móvil, exige confirmar pedidos en cada zona, comprueba que la cotización siga disponible si se agota la cuota de IA y fija el 8 de enero como fecha límite para decidir entre piloto y demostración.
2. **C tiene el mayor punto ciego.** Supone que poder rastrear una compra vuelve operable el canal. Un identificador vincula la cotización y el pedido, pero el distribuidor también debe responder a tiempo, gestionar faltantes y resolver discrepancias entre el precio cotizado y el final. Empezar en varias ciudades multiplica esa dependencia.
3. **Todas omitieron un criterio explícito para ampliar o pausar el piloto.** Varias proponen métricas, pero falta acordar antes de abrir cuántas cotizaciones válidas ofrece evidencia suficiente, qué porcentaje debe acabar en pedido confirmado dentro de qué plazo y cuántos incidentes críticos justifican pausar invitaciones. Sin eso, una primera venta puede confundirse con capacidad repetible.

### Revisión 2

1. **A ofrece el criterio de decisión más sólido.** Vincula la fecha con pruebas de pedido, móviles y continuidad operativa cuando se agota la cuota de IA. También fija una salida concreta si falla alguna condición. La recomendación ganaría rigor con umbrales acordados antes de reclutar usuarios.

2. **C tiene el mayor punto ciego.** Trata la confirmación del distribuidor como evidencia de una venta repetible. Un distribuidor puede confirmar y luego sustituir referencias o incumplir la entrega. Ampliar por ciudades con esa señal podría multiplicar incidencias aun si sube la conversión aparente.

3. **Todas omiten atribución comercial.** Una compra rastreada demuestra que Pictures puede encaminar pedidos. Para saber si aporta ventas nuevas o reduce el trabajo comercial, compararía una cohorte del piloto con el flujo habitual de WhatsApp y mediría pedidos efectivamente entregados, tiempo del distribuidor y margen después de IA y soporte. Esa comparación serviría para decidir la expansión nacional.

### Revisión 3

1. **La más fuerte es A.** Define un recorrido comprobable, exige verificar compra y operación en condiciones reales, y fija el 8 de enero para decidir. Su alternativa de demostración y lista de espera evita que la fecha obligue a abrir el acceso.
2. **El mayor punto ciego está en C.** Da por viable abrir un canal comercial si los clientes completan el recorrido y el distribuidor confirma el pedido. Esa prueba demuestra que el flujo funciona una vez. Las caídas por memoria y el agotamiento de cuotas obligan a demostrar que la cotización seguirá disponible con el cupo previsto.
3. **Todas dejan sin definir la regla para ampliar la beta.** Antes de invitar usuarios, acordaría quién decide, cuántos pedidos y ciudades aportarán evidencia suficiente, qué umbrales de confirmación, tiempo de respuesta y costo se aceptan, y qué incidente obliga a suspender las invitaciones. Una compra exitosa por zona es una comprobación inicial. La expansión requiere resultados repetibles.

### Revisión 4

1. **A es la más fuerte.** Exige un pedido real por zona anunciada, prueba el recorrido en móviles cuando se agota la cuota de IA y fija el 8 de enero para decidir. Así, la cobertura que se comunica al cliente queda ligada a lo que cada distribuidor puede atender.

2. **C tiene el mayor punto ciego.** Propone empezar en varias ciudades y mide pedidos confirmados. Un pedido confirmado todavía puede terminar en sustituciones, recargos o incumplimiento. Antes de sumar ciudades, registraría la entrega efectiva, las discrepancias respecto de la cotización y quién se hace cargo de resolverlas.

3. **Todas omiten cómo evitar el sesgo de selección.** Un piloto con decoradores conocidos y distribuidores especialmente diligentes puede funcionar y aun así sobreestimar la capacidad de atender al público general. Incluiría clientes nuevos y zonas con distintas condiciones de stock y entrega. Mediría por zona desde el inicio de la cotización hasta la entrega, incluyendo los abandonos y las solicitudes que quedan sin respuesta.

### Revisión 5

1. **A ofrece la decisión más sólida.** Define qué probar en el celular, exige un pedido real por zona y fija el 8 de enero como fecha límite. La demostración con lista de espera permite sostener el hito del 12 sin exponer a clientes a un recorrido que todavía falle.

2. **C tiene el mayor punto ciego.** Rastrear la confirmación del distribuidor deja sin comprobar si el cliente recibió las referencias, colores y cantidades correctos a tiempo para su evento. Ampliar a varias ciudades sobre esa señal puede multiplicar reclamos mientras las métricas parecen mejorar.

3. **Todas omiten ensayar qué recibe el cliente cuando el pedido falla.** Antes de abrir, probaría un faltante o una sustitución tras confirmar el pedido. El cliente debe saber quién responde, cuándo le avisan y cómo puede aceptar el cambio, corregir el pedido o cancelarlo. Esa prueba aterriza el riesgo para la marca en una situación que el equipo puede observar y resolver.

## Síntesis de la presidencia

## Dónde coincide el consejo

Los cinco consejeros ven viable para el 12 de enero una beta acotada con condiciones de salida. El lanzamiento nacional con suscripciones carece de evidencia suficiente de cobro, precisión y operación. La revisión interna estimó un error porcentual absoluto medio del 25–30 % en conteos por foto. El expediente tampoco registra un total verificado para una foto orgánica real, y una caída de producción por memoria el 27 de noviembre dejó pendiente comprobar capacidad y recuperación.

## Dónde discrepa

El Expansionista propone varias ciudades desde el inicio para medir demanda y activar la red de distribuidores. El Ejecutor acota la cobertura a zonas con pedido comprobado. El Contrario condiciona la compra integrada a probar Shopify. Primeros principios admite un distribuidor como vía comercial si el pedido se puede cerrar. El Observador externo exige que el cliente sepa desde el inicio quién confirma el precio, el stock y la entrega. La presidencia adopta cobertura acotada y usa al distribuidor como primer canal verificable.

## Puntos ciegos que reveló la revisión

Los cinco revisores eligieron el plan operativo del Ejecutor. También señalaron el riesgo de tomar un pedido confirmado como señal para ampliar la cobertura. Hay que seguir cada pedido hasta la entrega y ensayar un faltante o sustitución con un responsable, un plazo de aviso y una opción de corrección o cancelación. Para ampliar, acordar por adelantado la muestra, los umbrales de entrega, tiempos y costo, y quién pausa invitaciones ante un incidente crítico. Incluir decoradores nuevos y comparar con el WhatsApp habitual ayuda a medir el aporte comercial de Pictures.

## Recomendación

**Aplazar la salida nacional con Free, Plus y Premium.** Conservar el 12 de enero como piloto gratuito por invitación, con un flujo móvil de plantilla validada, cotización de catálogo y pedido atendido por un distribuidor. Calcular materiales desde la plantilla y dejar fuera del piloto el conteo por foto, el 3D orgánico avanzado y las suscripciones. Shopify entra cuando exista una compra comprobada de punta a punta para el alcance anunciado.

**Decidir el 8 de enero.** Abrir cupos solo con un pedido real entregado por zona, un caso de faltante ensayado, pruebas con usuarios externos en iOS Safari y Android, y aprobación de los avisos de privacidad. Ingeniería debe comprobar la carga al cupo previsto, la continuidad de la cotización con la IA indisponible y una restauración y reversión ensayadas. Comercial y Operaciones deben confirmar cobertura, responsable de soporte y presupuesto. Si alguna condición sigue abierta, usar el 12 para una demostración y una lista de espera. Fijar la salida nacional tras verificar entrega repetible, capacidad, cobro y cada promesa pública de precisión.

## Qué hacer primero

El lunes 30 de noviembre, reunir a Producto, Ingeniería y Comercial con un distribuidor para ejecutar **un pedido real desde el teléfono hasta la entrega**. Registrar dónde se corta el recorrido y asignar responsable y fecha a cada bloqueo.

## Fuentes internas

- [Deck original de 14 diapositivas](</home/david/Downloads/Costumer journey  actualizada.pdf>)
- [Revisión del deck y registro del incidente del 27 de noviembre](../2026-11/W5/2026-11-27.md)
- [Pendientes del piloto de Pictures](../PENDING.md)
