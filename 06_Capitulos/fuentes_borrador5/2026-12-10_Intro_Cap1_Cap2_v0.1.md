# INTRODUCCIÓN
Somos Diego Bermeo y Victor Segura, estudiantes de la carrera de Negocios Digitales de la Universidad Politécnica Salesiana, y presentamos este trabajo técnico como requisito para titularnos. La idea nació en el proyecto integrador de la carrera, en el que conocimos de cerca cómo atiende a sus clientes la Constructora Torvesa, una empresa de Quito, y vimos que muchas solicitudes se quedaban en el celular de una sola persona porque casi todo el equipo pasa el día en obra.

De ahí sale el motivo de este trabajo. Torvesa no tiene una herramienta que reciba las solicitudes, avise al responsable y guarde la historia de cada cliente, así que cada cotización se prepara casi desde cero y depende de lo que recuerde el vendedor. Por eso diseñamos un sistema de automatización para su gestión comercial, que ordena la información que la empresa ya tiene y la pone al alcance de quien atiende al cliente.

El sistema usa inteligencia artificial, pero de una forma concreta y medida. El cliente no conversa con un robot: la inteligencia artificial ayuda al asesor a buscar el historial y a preparar un borrador, y una persona lo revisa, lo aprueba y habla con el cliente. No buscamos competir con las plataformas de las grandes empresas ni entrenar un modelo propio, sino resolver un problema del día a día con los datos de la misma empresa. El resultado es un diseño con un prototipo que funciona y que se prueba de forma controlada.

El documento tiene seis capítulos. El primero explica el problema, la justificación, los objetivos y el alcance. El segundo reúne las teorías que sostienen la propuesta y lo que se ha investigado hasta hoy. El tercero describe la metodología. El cuarto presenta el diagnóstico, el diseño del sistema y su análisis económico. El quinto expone las pruebas y sus resultados, y el sexto cierra con las conclusiones y las recomendaciones.

# CAPÍTULO I
# EL PROBLEMA
## Contexto general
La Constructora Torvesa es una sociedad domiciliada en Quito que inició actividades el 5 de agosto de 2010. Su actividad registrada es la construcción de carreteras, calles y otras vías, y además ejecuta obras de ingeniería civil (Servicio de Rentas Internas [SRI], 2026). Trabajan en ella 30 personas entre personal administrativo, comercial y técnico, y su cartera es de 33 clientes, sobre todo empresas, inmobiliarias y personas que piden una cotización directa. Todo se vende por proyecto, es decir, cada solicitud necesita una proforma a medida con materiales, cantidades, rubros y plazos, y por eso su elaboración depende del tiempo y del conocimiento de quien la prepara.

La empresa trabaja en un sector que usa poca tecnología. En Chile, el 68 % de las micro y pequeñas constructoras está en las etapas iniciales de su digitalización, el porcentaje más alto entre los sectores analizados (Cathles et al., 2023, p. 5), y una revisión de la literatura explica que la organización por proyectos le impide a la construcción recoger y aprovechar los datos de sus clientes (Samuelson y Stehn, 2023, p. 400). En Ecuador, además, el sector cayó 1,7 % en 2023 y 7,9 % en 2024, y recién en 2025 creció 2,7 % (Banco Central del Ecuador [BCE], 2026a, pp. 22–23), así que perder un cliente por no contestarle a tiempo pesa más.

Mientras tanto, la inteligencia artificial (IA) se vuelve más accesible, pero las empresas pequeñas van detrás. En los países de la Organización para la Cooperación y el Desarrollo Económicos (OCDE) la usa el 11,9 % de las empresas pequeñas, frente al 40 % de las grandes (OECD, 2025a, p. 6). En las micro, pequeñas y medianas empresas ecuatorianas se usa poco y sobre todo en marketing, y una de las barreras principales es que no tienen sus datos ordenados (Pérez-Campdesuñer et al., 2025). Torvesa está en esa situación: antes de pensar en inteligencia artificial, necesita que su información comercial exista en un solo lugar.

## Descripción del problema
El problema es tecnológico: Torvesa no tiene una herramienta que conserve su conocimiento comercial (historial de clientes, plantillas y cotizaciones anteriores) y que lo ponga a disposición del vendedor para responder en menos tiempo. Esto se nota en tres puntos:

- **Las solicitudes esperan.** Llegan al WhatsApp personal de un socio o de un ingeniero que suele estar en obra, y nadie recibe un aviso ni queda como responsable.
- **Cada cotización empieza casi desde cero.** El vendedor busca cotizaciones anteriores, recalcula rubros y arma el documento con archivos dispersos, normalmente al volver a la oficina.
- **La historia del cliente vive en una persona.** Lo que pidió, lo que se le ofreció y lo que está pendiente queda en el celular y en la memoria del vendedor. Si esa persona sale de la empresa, se lleva el historial.

A este último punto la literatura lo llama amnesia institucional, la incapacidad de una organización de recordar y usar el conocimiento del pasado, que empeora con la rotación del personal (Stark, 2024, p. 3). Contratar más gente o repartir distinto el trabajo son decisiones de la gerencia y no forman parte de este proyecto.

De ahí sale la pregunta que guía el trabajo: ¿cómo debe diseñarse un sistema de automatización que permita a la Constructora Torvesa responder a sus prospectos en el menor tiempo posible, dar continuidad a la atención y conservar un historial verificable de cada cliente?

## Evidencias del problema
En un censo a las cinco personas de la gerencia y la operación de Torvesa, cuatro dijeron que el primer contacto debería darse en menos de 15 minutos, pero tres revisan los mensajes cada tres o cuatro horas o solo al llegar a casa, y a cuatro de ellas los clientes les escriben a su WhatsApp personal (Bermeo y Segura, 2026, p. 10). Es decir, la propia empresa espera una rapidez que hoy no puede cumplir con las herramientas que tiene.

Dos entrevistas a profesionales de otras empresas apuntan a lo mismo. Un jefe de equipo de ventas del sector contó que la atención se lleva a mano por Slack, WhatsApp y llamadas, y una especialista de compras explicó que el tiempo se pierde con los pedidos incompletos y que sin un historial tendría que volver a llamar al cliente y al proveedor. No son datos de Torvesa, pero ayudan a entender que el problema no es solo de una empresa. El detalle está en el capítulo IV.

Fuera de la construcción pasa algo parecido. En 2024, una prueba con clientes incógnitos en 1.000 empresas de software encontró que 635 nunca respondieron la solicitud (Koushik, 2024), mientras que el 83 % de los clientes espera hablar con alguien de inmediato cuando contacta a una empresa (Salesforce Research, 2022, p. 16). Estas dos fuentes vienen de empresas que venden software, por eso se toman como contexto y no como prueba del caso.

## Delimitación del problema
El estudio se centra en tres procesos del área comercial de Torvesa: la recepción de las solicitudes, la elaboración de la cotización y la conservación del historial de cada cliente. Se parte de TEAMSLASH, la plataforma que los autores ya desarrollaron, con un formulario web, un servidor propio y avisos al celular por la aplicación Slack, y sobre ella se diseñan tres componentes:

- Una bóveda de conocimiento comercial en Obsidian, una aplicación de notas enlazadas, con fichas de clientes, plantillas y cotizaciones anteriores.
- Un asistente de IA que consulta la bóveda y le propone al asesor un borrador, que una persona revisa antes de enviarlo.
- Un registro verificable, en el que cada evento queda con una huella digital que cambia si alguien lo altera.

El trabajo se desarrolla en Quito, entre octubre de 2026 y enero de 2027.

## Justificación
### Relevancia práctica
La empresa gana un historial centralizado. Si el vendedor está en obra, otra persona puede atender al cliente sin pedirle que repita todo, y si deja la empresa, la información se queda. Las plantillas y las cotizaciones anteriores acortan la preparación de cada respuesta, y la gerencia puede ver quién atendió, cuándo y por qué se perdió un cliente.

### Relevancia académica
Los estudios sobre IA en las pymes ecuatorianas miden su adopción con encuestas, pero no prueban una herramienta concreta dentro de una empresa (Pérez-Campdesuñer et al., 2025). En la búsqueda hecha en SciELO, Redalyc, el repositorio de la UPS y OpenAlex (2021–2026) no encontramos trabajos sobre gestión de clientes o IA para la atención comercial en pymes constructoras de la región. Este proyecto aporta un caso con tiempos registrados por el propio sistema.

### Viabilidad del estudio
El estudio es viable porque Torvesa dio su carta de autorización, la plataforma base ya existe, Obsidian es gratuito para uso comercial (Obsidian, 2025) y el asistente se paga por consumo, con un costo bajo durante las pruebas.

### Impacto esperado
Se espera que el primer contacto baje de 15 minutos, que la cotización tome menos tiempo y que cualquier miembro autorizado encuentre el historial de un cliente en minutos. Las pruebas de dos semanas darán una primera evidencia, y la adopción definitiva la decidirá la empresa.

## Objetivos
### Objetivo general
Diseñar un sistema de automatización para la gestión comercial de la Constructora Torvesa, que integre el CRM móvil TEAMSLASH con una bóveda de conocimiento comercial en Obsidian, un asistente de inteligencia artificial para la elaboración de respuestas y cotizaciones y un registro verificable de eventos, y validarlo mediante una validación del diseño en operación experimental controlada de dos semanas que mida su efecto sobre el tiempo de respuesta, la continuidad de la atención y la trazabilidad del historial de cada cliente.

### Objetivos específicos
- **OE1.** Diagnosticar los procesos actuales de captación, cotización y atención de clientes (el proceso actual, conocido como AS-IS) y establecer la línea base de tiempos de respuesta, fuga (clientes que se pierden antes del primer contacto), capacidad de recuperar información y usabilidad, incluida la percepción de los clientes.
- **OE2.** Diseñar la arquitectura y los procesos objetivo (los procesos con el sistema, conocidos como TO-BE) del sistema (bóveda de conocimiento, asistente de IA con plantillas de cotización y registro verificable), con requisitos funcionales, análisis de viabilidad técnica y económica para Torvesa (valor actual neto [VAN] y tasa interna de retorno [TIR]) en dos planes de servicio, y controles conforme a la Ley Orgánica de Protección de Datos Personales (LOPDP).
- **OE3.** Desarrollar un prototipo funcional de los componentes del sistema mediante sprints incrementales (ciclos cortos de trabajo que terminan cada uno con una parte funcionando) sobre la infraestructura existente de TEAMSLASH.
- **OE4.** Validar el diseño del sistema mediante tres casos de prueba y una validación del diseño en operación experimental controlada de dos semanas, midiendo los indicadores definidos frente a la línea base.
- **OE5.** Documentar el manual de operación, los lineamientos de gobierno de la información y la transferencia al equipo de Torvesa.

### Relación con los objetivos vinculados al aprendizaje
Cada objetivo específico cumple una parte del objetivo general, responde a un objetivo vinculado al aprendizaje (OVA) de la carrera y tiene un lugar en el documento donde se ve su resultado:

- **OE1, diagnóstico.** Da el punto de partida para saber qué se automatiza. OVA 4.1, identificar y analizar problemas complejos, y OVA 5.1, analizar datos de desempeño organizacional. Su resultado está en el capítulo IV.
- **OE2, diseño.** Define el sistema que nombra el objetivo general. OVA 4.2, formular alternativas de solución fundamentadas, OVA 6.2, evaluar la viabilidad técnica y económica, y OVA 6.3, aplicar principios de seguridad y normativa digital. Capítulo IV.
- **OE3, prototipo.** Demuestra que el diseño se puede construir. OVA 4.3, aplicar métodos y herramientas de la profesión, y OVA 6.1, desarrollar soluciones digitales innovadoras. Capítulos IV y V.
- **OE4, validación.** Mide el efecto sobre el tiempo de respuesta, la continuidad y la trazabilidad. OVA 5.4, evaluar el impacto de la gestión digital mediante indicadores clave de desempeño. Capítulo V.
- **OE5, documentación.** Deja el sistema en manos de la empresa. OVA 5.3, proponer planes de implementación considerando recursos, cronograma y gestión de riesgos. Capítulo VI y anexos.

## Preguntas orientadoras
Como es un proyecto técnico no se plantea una hipótesis, sino cuatro preguntas que guían el desarrollo:

- **PO1.** ¿Qué pasos del proceso actual provocan demoras y pérdida de información entre la oficina y la obra?
- **PO2.** ¿Qué información mínima deben tener la ficha del cliente y las plantillas para que el vendedor, o quien lo reemplace, responda sin reconstruir la historia del cliente?
- **PO3.** ¿Qué reglas de asignación, alerta y seguimiento evitan que una solicitud quede sin respuesta?
- **PO4.** ¿Cómo asegurar que el historial comercial no se altere sin que se note y sin exponer datos personales?

## Metas de validación
- **M1.** Mediana del tiempo de primer contacto menor a 15 minutos. Es una meta de diseño que coincide con lo que pide la empresa, no un estándar probado.
- **M2.** Menor tiempo para elaborar una cotización con el asistente que sin él.
- **M3.** Menos clientes perdidos antes del primer contacto que en la línea base.
- **M4.** Menos tiempo y más aciertos al recuperar el historial de un cliente que atiende otra persona.
- **M5.** Detección del 100 % de las alteraciones simuladas en el registro.
- **M6.** Puntaje de 68 o más en la escala de usabilidad del sistema (SUS), que es su valor de referencia (Hyzy et al., 2022, p. 2), con la versión validada en español (Sevilla-Gonzalez et al., 2020).

## Alcance
- **Qué incluye:** la captación, el primer contacto, la cotización asistida, el historial del cliente, el registro verificable y la usabilidad, para los clientes privados de Torvesa.
- **Qué no incluye:** la negociación, la facturación, la ejecución de la obra, la contratación pública ni las decisiones sobre el personal.
- **Dónde y cuándo:** Constructora Torvesa, Quito, de octubre de 2026 a enero de 2027, con pruebas de dos semanas en diciembre de 2026.
- **Con quién:** los colaboradores y clientes de Torvesa y las solicitudes que ingresen durante las pruebas.
- **Limitaciones:** es un solo caso, sin grupo de control, así que los resultados no se generalizan. En dos semanas pueden entrar pocas solicitudes, y en ese caso los resultados se leen como descriptivos. El registro prueba que un dato no se alteró, pero no que fuera verdadero al escribirlo. El análisis económico usa supuestos en lo que la empresa todavía no entrega.

# CAPÍTULO II
# MARCO TEÓRICO
Este capítulo presenta primero las teorías y los modelos en los que se apoya el sistema, después el estado del arte, es decir, lo que se ha investigado y aplicado hasta la fecha, y luego la base legal. Cierra con una discusión crítica de lo que falta y de lo que la inteligencia artificial todavía no hace bien.

## Bases teóricas
### Teoría de la gestión de la relación con el cliente (CRM)
La gestión de la relación con el cliente (*customer relationship management*, CRM) sostiene que una empresa conserva mejor a sus clientes cuando reúne y analiza sus datos, y su capacidad en este campo se mide justamente por cómo los analiza (Chatterjee et al., 2023, p. 1299). Una parte de ella es la gestión de prospectos, que califica a cada interesado según su probabilidad de compra. Puede hacerse de forma tradicional, con la experiencia del vendedor, o predictiva, con algoritmos (Wu et al., 2024, p. 69).

La teoría se ha probado en empresas pequeñas. En 284 pymes manufactureras de Yemen, el CRM basado en tecnología y el enfoque en clientes clave mejoraron el desempeño (AlQershi et al., 2020, pp. 9–12). **En este trabajo** la seguimos para decidir qué se guarda de cada cliente y por qué: la ficha, la solicitud, el responsable y el motivo de pérdida. Nos quedamos en el enfoque tradicional, porque Torvesa no tiene todavía los datos que pide uno predictivo.

### Teoría de la zona de tolerancia del cliente
Zeithaml, Berry y Parasuraman propusieron en 1993 que el cliente no tiene una sola expectativa, sino dos: el servicio deseado, que es el que le gustaría recibir, y el servicio adecuado, que es el mínimo que acepta. Entre los dos está la zona de tolerancia (Zeithaml et al., 1993, como se citó en Campos y Nóbrega, 2009, p. 56). Dentro de esa zona la persona se siente cómoda con el servicio (Campos y Nóbrega, 2009, p. 58), y cuanto más importante es para ella un aspecto, más estrecha y exigente es su zona. Un estudio con 500 clientes de comida rápida lo confirmó (Campos y Nóbrega, 2009, p. 56).

**En este trabajo** la usamos para no depender de un único número. En lugar de decir solo "15 minutos", se fija un nivel deseado y un mínimo aceptable para cada relación: asesor con cliente, IA con asesor, IA con gerencia y gerencia con cliente. Los niveles se proponen en el capítulo V y se ajustan con la encuesta en la empresa.

### Modelo SECI de creación del conocimiento
Nonaka y Takeuchi explican que el conocimiento de una organización crece cuando pasa de tácito, lo que la persona sabe pero no ha escrito, a explícito, lo que queda registrado, en cuatro fases: socialización, externalización, combinación e internalización (Böhm y Durst, 2026, pp. 107–108). La fase que nos interesa es la externalización, que convierte lo que alguien sabe en información que existe sin depender de esa persona (Böhm y Durst, 2026, p. 110).

**En este trabajo** la bóveda cumple esa fase: la ficha saca de la memoria del vendedor lo que pidió el cliente, lo que se le ofreció y lo que falta. El mismo modelo nos dice que la herramienta sola no alcanza, por eso la ficha se crea desde la solicitud y no como una tarea aparte que el vendedor puede olvidar.

### Modelo de generación aumentada por recuperación (RAG)
Lewis y sus colaboradores propusieron la generación aumentada por recuperación (*retrieval-augmented generation*, RAG): antes de responder, el modelo de lenguaje busca en un conjunto de documentos y apoya su respuesta en lo que encuentra (Lewis et al., 2020, p. 9459). Sus autores comprobaron que así inventa menos que un modelo sin recuperación (p. 9464). En una aplicación empresarial los elementos inventados bajaron de hasta el 21 % a menos del 7,5 % (Béchard y Marquez Ayala, 2024, p. 233).

**En este trabajo** el asistente aplica este modelo sobre los documentos de Torvesa y cita cuáles usó. No entrena un modelo propio (*machine learning*), porque la empresa no tiene un historial digital suficiente. Como la técnica reduce los errores pero no los elimina, todo borrador pasa por una persona.

### Modelo de agentes de inteligencia artificial y niveles de autonomía
Un agente es un sistema que percibe su entorno y actúa sobre él para cumplir un objetivo. Wang y sus colaboradores revisaron los agentes basados en modelos de lenguaje y proponen una arquitectura de cuatro módulos: el perfil, que define su papel, la memoria, la planificación y la acción (Wang et al., 2024, sección 2). Feng y sus colaboradores añaden que la autonomía de un agente es una decisión de diseño y no una consecuencia de lo capaz que sea, y distinguen cinco niveles según el papel de la persona: operador, colaborador, consultor, aprobador y observador (Feng et al., 2025, p. 1).

**En este trabajo** seguimos los dos modelos. Del primero tomamos la arquitectura: cada agente tiene un perfil con una sola tarea (por ejemplo, recepción, cotizaciones o historial), su memoria es la bóveda y sus acciones están limitadas por permisos. Del segundo tomamos la autonomía baja: la persona dirige y decide, y además aprueba cada borrador antes de que salga. La teoría es reciente y todavía no hay una versión probada para constructoras pequeñas, así que lo que presentamos es un prototipo.

### Teoría de la gestión de procesos de negocio (BPM)
La gestión de procesos de negocio (*business process management*, BPM) estudia el trabajo como una secuencia que se puede dibujar, medir y mejorar: primero se modela cómo se hace hoy (AS-IS) y después cómo debería hacerse (TO-BE). Su notación BPMN está pensada para que la entiendan las personas del negocio y las técnicas (Object Management Group, 2013, p. 1). En pymes se ha usado para documentar procesos que no tenían registros (Martínez Mendoza et al., 2023, p. 4836).

**En este trabajo** sirve para encontrar dónde se pierde tiempo en Torvesa y para definir el orden de las tareas con el sistema. Una parte de la teoría ya habla de sistemas de procesos apoyados en IA que actúan dentro de límites fijados (Dumas et al., 2022, p. 2), que es la misma idea que seguimos con los agentes.

### Modelo unificado de aceptación y uso de la tecnología (UTAUT)
Este modelo explica que una persona usa una tecnología cuando la encuentra útil y satisfactoria. Chatterjee y sus colaboradores lo probaron con 315 usuarios de CRM con IA en la India, y encontraron que la calidad del sistema y la satisfacción influyen en la intención de usarlo (Chatterjee et al., 2023, p. 1299).

**En este trabajo** nos dice que el sistema debe llegar por un canal que el equipo ya usa, como Slack, y que hay que medir si resulta fácil. Para eso se aplica la escala SUS, de diez preguntas, cuya referencia es de 68 puntos (Hyzy et al., 2022, p. 2).

### Esquema de sellado con huellas encadenadas
Haber y Stornetta (1991) propusieron sellar documentos digitales con su huella y enlazar cada sello con el anterior, de modo que no se pueda cambiar uno sin que se note (pp. 103–104). La huella se calcula con un algoritmo como SHA-256: si el documento cambia, la huella también cambia (National Institute of Standards and Technology [NIST], 2015, p. iv).

**En este trabajo** cada evento comercial guarda su huella y la del evento anterior. No hace falta una cadena de bloques pública ni criptomonedas, y en el registro no entran datos personales.

### Principio de software local primero (local-first)
Kleppmann y sus colaboradores proponen que la copia principal de los datos esté en el dispositivo del usuario, para leerlos y cambiarlos aun sin conexión y sincronizarlos después (Kleppmann et al., 2019, p. 157). **En este trabajo** ese principio justifica Obsidian, que guarda las fichas como archivos de la propia empresa.

## Estado del arte
### La gestión comercial con apoyo tecnológico
Las investigaciones recientes coinciden en que la tecnología mejora la gestión comercial si el equipo la acepta. Wu et al. (2024) revisaron 44 estudios y encontraron que calificar prospectos con algoritmos tiene un efecto positivo en las ventas (p. 69). Gil-Gomez et al. (2020) ven en el CRM una herramienta para innovar el negocio de las pymes (p. 2733), aunque su modelo no se ha comprobado con datos (p. 2745). En constructoras pequeñas, lo más cercano que encontramos aplica inteligencia de negocios a las compras públicas en Chile (Peña-Ramírez et al., 2024).

### La inteligencia artificial en las ventas
En una empresa de salud, el uso de IA generativa por 163 vendedores se relacionó con una mayor eficacia del proceso de ventas (β = 0,487) y con un mejor desempeño (β = 0,274), porque los ayuda a preparar propuestas y notas y les libera tiempo (Rodriguez et al., 2025, pp. 14 y 20). También se ha probado para redactar propuestas comerciales con documentos propios (Bakiyalakshmi et al., 2026). Pero casi todo sigue en prueba: de 13 profesionales que aplican RAG en la industria, 12 ubican sus casos en desarrollo o prototipo (Brehme et al., 2025, p. 10).

### Los agentes de IA frente al cliente
Cuando la IA habla sola con el cliente, los resultados son menos buenos. Entre el 53 % y el 77 % de las personas encuestadas en varios estudios tuvo una mala experiencia con un chatbot (Ren y Zhang, 2026), y en una encuesta a 5.728 clientes el 64 % prefería que las empresas no usaran IA en su atención, y el 53 % pensaría en irse a la competencia (Gartner, como se citó en Ren y Zhang, 2026). Los mismos autores describen el bucle en el que el cliente repite su pregunta sin llegar a una persona. Gartner (2025) calcula que para 2028 habrá diez veces más agentes que vendedores, pero que menos del 40 % de los vendedores dirá que mejoraron su productividad. Estos datos explican por qué en nuestro diseño la IA trabaja para el asesor y no reemplaza su conversación con el cliente.

### La inteligencia artificial en las pymes de América Latina y del Ecuador
En las pymes latinoamericanas la adopción es incipiente y la frenan la falta de talento, de financiamiento y de cultura digital (Hernández Vega et al., 2026, p. 1080). En Ecuador, un estudio con 385 mipymes encontró que faltan profesionales y bases de datos estructuradas (Pérez-Campdesuñer et al., 2025). Sin datos ordenados la IA no tiene qué consultar, y por eso la bóveda va antes que el asistente.

### La transformación digital de la construcción
Dos condiciones frenan al sector: vende a otras empresas, lo que limita el diálogo con el cliente final, y trabaja por proyectos (Samuelson y Stehn, 2023, p. 400). Como cada proyecto junta empresas distintas, lo aprendido se transfiere con dificultad al siguiente (p. 388). Este trabajo atiende esa transferencia dentro de una sola empresa.

### Antecedente propio: TEAMSLASH
En el proyecto integrador desarrollamos TEAMSLASH, que capta la solicitud en un formulario web, la registra en un servidor propio y avisa al equipo por Slack (Bermeo y Segura, 2026, p. 5). A esa base se le suman ahora la bóveda, el asistente y el registro verificable. De ese proyecto solo se retoma el censo a cinco personas de la empresa. La encuesta a 30 colaboradores no se usa porque sus datos eran simulados.

## Bases legales y normativas
- **Ley Orgánica de Protección de Datos Personales (LOPDP, 2021) y su Reglamento (Decreto Ejecutivo 904, 2023).** Los datos se tratan con una base legal, como el consentimiento libre e informado (arts. 7 y 8), se conservan solo el tiempo necesario (art. 10, lit. i) y el titular debe saber para qué se usan (art. 12). En el sistema esto se ve en el formulario, en la separación de los contactos y en el uso de códigos.
- **Ley de Comercio Electrónico, Firmas y Mensajes de Datos (2002).** Da a los mensajes de datos el mismo valor que a los documentos escritos (art. 2), lo que respalda los registros del sistema.
- **Uso de IA en las organizaciones.** El 70 % de las organizaciones del país no tiene una regulación interna para la IA (Revelo, 2026), por eso el diseño incluye reglas de uso del asistente.

## Discusión crítica
La literatura coincide en que la tecnología ayuda cuando la persona la acepta (Chatterjee et al., 2023) y en que la IA libera tiempo de tareas administrativas (Rodriguez et al., 2025). Pero al comparar las fuentes vemos tres vacíos:

- La evidencia sobre IA en ventas se basa en lo que declaran los vendedores de empresas grandes, y casi no hay tiempos reales registrados por un sistema.
- Los estudios en pymes de la región miden si usan IA, pero no prueban una herramienta dentro de una empresa.
- No encontramos trabajos que apliquen IA con documentos propios a las cotizaciones de una constructora pequeña de la región.

También hay que ser críticos con nuestra propia propuesta. Si a muchos de nosotros nos cuesta hablar con un bot de WhatsApp, al cliente de una constructora le pasa lo mismo, y una IA que cae en bucle es un retroceso aunque conteste en segundos. Para ese cliente puede ser mejor una persona que tarda unos minutos que un robot que responde al instante y no entiende. Tampoco las empresas grandes han resuelto esto del todo, así que no prometemos hacerlo nosotros.

Por eso este trabajo toma una posición intermedia: la IA busca, ordena y propone, y el asesor decide y conversa. El aporte no está en inventar una tecnología nueva, sino en juntar teorías conocidas para resolver un problema real de una empresa ecuatoriana y medir si de verdad ayuda.
