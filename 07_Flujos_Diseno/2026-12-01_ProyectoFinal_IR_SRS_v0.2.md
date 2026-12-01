---
titulo: "Proyecto final de IR: especificación de requerimientos (SRS) del sistema de gestión comercial de Torvesa"
version: v0.2
fecha: 2026-12-01
autor_borrador: "Claude Opus 5.5 (Victor revisa)"
asignatura: "Ingeniería de Requerimientos, Usabilidad y UX (Ing. Joshua Proaño)"
base: "2026-10-27_Elicitacion_Requerimientos_v0.1 · 2026-10-31_Casos_Uso_y_Modelo_Conceptual_v0.1 · Deber 1 (entregado 22-nov) · Deber 2 parte Victor v4 · 2026-11-22_Deber2_Resultados_Validacion_E7 · 2026-11-23_Comparacion_Deber1_Victor_Diego"
estado: "v0.2: corrige los 12 defectos de la revisión formal (6.1); falta el informe firmado de E7 (6.3) y la segunda revisión"
tags: [proyecto-final, requerimientos, srs, 29148, 25010, moscow, invest, trazabilidad, victor]
---

# Especificación de requerimientos (SRS) · v0.2

> [!info] Para qué es este archivo
> Es la fuente en `.md` (para la IA) de la SRS en PDF del proyecto final. El PDF para el profe se arma desde aquí, sin códigos internos sin explicar. La estructura sigue el contenido que la norma ISO/IEC/IEEE 29148:2018 pide para una SRS: introducción, descripción general, requisitos específicos, verificación y anexos. El número de cláusula no se cita porque no se verificó en la norma [FALTA-FUENTE: abrir 29148 y anotar la cláusula del contenido de la SRS].

> [!warning] Lo que no se inventa
> - **E7 no es de Torvesa.** Es jefe de equipo de ventas y asesor comercial de otra empresa del mismo sector. Sirve como usuario representativo, no como dato de Torvesa.
> - En los anexos solo van iniciales. Los originales firmados siguen en `05_Datos_Campo/_crudo/` y no se suben.
> - Nunca se dice «piloto» ni «implementado»: se dice **validación del diseño en operación experimental controlada**.

## Control de versiones

| Versión | Fecha | Autor | Cambio |
|---|---|---|---|
| 0.1 | 30-nov-2026 | Borrador con apoyo de IA (Claude); revisa Victor | Primera SRS: une la elicitación del 27-oct, los Deberes 1 y 2 y la validación con E7 del 22-nov |
| 0.1 | 30-nov-2026 | Claude, ajuste con los audios de clase | Sin nombres de productos en RQ-03, RQ-09, RQ-10, RQ-15 y RQ-24; módulos y orden lógico (§3.1) |
| 0.1 | 30-nov-2026 | Claude, con el audio de la sesión del 30-nov | Validación con A. C. (6.3 y anexo H); SC-05 y SC-06; conflictos CON-09 y CON-10 |
| 0.2 | 1-dic-2026 | Victor Segura y Diego Bermeo, con apoyo de IA (Claude) | Corrige los 12 defectos de la revisión formal de J. S. M. A. (6.1): RQ-01, RQ-12 y RQ-25 se dividen (las partes nuevas son RQ-26 a RQ-30, para tener un solo formato de ID); nuevos RQ-31 (SC-05) y RQ-32 (aviso fallido); umbrales de 3.3 unificados; A. C. usó el prototipo al final de la sesión (6.3); escalabilidad a un servidor propio (2.7) |
| 1.0 | [FALTA-DATO: fecha] | Victor Segura y Diego Bermeo; aprueba [FALTA-DATO] | **Línea base**, la versión oficial de referencia: la que se entrega, ya validada. Desde aquí, cada cambio pasa por el registro de cambios |

---

## 1. Introducción

### 1.1 Propósito
Este documento dice **qué debe hacer** el sistema de gestión comercial de Torvesa y **cómo se comprueba** que lo hace. Lo usan cuatro públicos: el equipo (Victor y Diego) para construir y probar, la gerencia de Torvesa para aprobar, la tutora para revisar el alcance y el docente de la asignatura para evaluar el proceso de ingeniería de requerimientos.

### 1.2 Alcance del sistema
El sistema se llama **TEAMSLASH** y tiene cuatro partes:
1. **Captación y aviso:** formulario web, registro central de solicitudes y aviso al equipo comercial en Slack.
2. **Atención y seguimiento:** quién toma cada solicitud, la hora del primer contacto, los estados, el recordatorio a los 15 minutos y el reporte de cada lunes.
3. **Bóveda de conocimiento:** fichas de clientes, plantillas y cotizaciones anteriores en Obsidian, con un asistente de IA que propone borradores que siempre revisa una persona.
4. **Registro verificable:** cada evento queda con una huella SHA-256 encadenada, para detectar si alguien lo altera.

**Fuera del alcance:** negociación, facturación y cobranza; avance de obra; contratación pública; envío automático de cotizaciones; WhatsApp Business oficial y aplicación móvil nativa (ver 7.1).

**Beneficio esperado:** responder a cada solicitud en menos de 15 minutos (meta M1), cotizar más rápido (M2), perder menos clientes antes del primer contacto (M3), que el historial sea de la empresa y no de cada vendedor (M4) y poder probar que el registro no se alteró (M5).

### 1.3 Definiciones en palabras simples

| Término | Qué quiere decir aquí |
|---|---|
| Solicitud | Pedido de información o cotización que hace un cliente potencial (prospecto) |
| Primer contacto | El momento en que el asesor **logra hablar** con el cliente. Verlo o asignarlo no cuenta, y una llamada sin respuesta tampoco (definición de E7, 22-nov) |
| Ficha del cliente | Nota con un código (por ejemplo CLI-0001) que reúne todo lo hablado con ese cliente |
| Huella SHA-256 | Un «resumen» de un documento que cambia si se cambia una sola letra |
| MoSCoW | Forma de priorizar: **M**ust (tiene que estar), **S**hould (debería), **C**ould (podría) y **W**on't (esta vez no) |
| INVEST | Seis preguntas para revisar una historia de usuario: ¿es Independiente, Negociable, Valiosa, Estimable, pequeña (*Small*) y se puede probar (*Testable*)? |
| Historia de usuario (HU) | Un requerimiento contado desde quien lo usa: «Como…, quiero…, para…» |
| Dado / Cuando / Entonces | Forma de escribir el criterio de aceptación: la situación, la acción y el resultado que se espera |
| Validar | Preguntar a los interesados si el requerimiento es **el correcto** |
| Verificar | Revisar si el requerimiento está **bien escrito** |
| LOPDP | Ley Orgánica de Protección de Datos Personales del Ecuador (2021) |
| LLM | El servicio externo de IA que escribe los borradores |

### 1.4 Referencias
- Agile Business Consortium. (s. f.). *MoSCoW prioritisation* (DSDM). https://www.agilebusiness.org/?p=1907
- Cohn, M. (2004). *User stories applied: For agile software development*. Addison-Wesley.
- ISO/IEC 25010:2023. *Systems and software engineering — Product quality model*. [FALTA-FUENTE: tomada de la plantilla de clase; verificar los nombres oficiales de las características en español]
- ISO/IEC/IEEE 29148:2018. *Systems and software engineering — Life cycle processes — Requirements engineering*. [FALTA-FUENTE: tomada de la plantilla de clase]
- Kano, N., Seraku, N., Takahashi, F. y Tsuji, S. (1984). Attractive quality and must-be quality. *Journal of the Japanese Society for Quality Control, 14*(2), 147-156. https://doi.org/10.20684/quality.14.2_147
- Ley Orgánica de Protección de Datos Personales. (2021). Registro Oficial 5.º Suplemento n.º 459, 26 de mayo de 2021.
- Wake, B. (2003, 17 de agosto). *INVEST in good stories, and SMART tasks*. XP123. https://xp123.com/invest-in-good-stories-and-smart-tasks/
- Washizaki, H. (Ed.). (2025). *SWEBOK Guide V4.0a*. IEEE Computer Society. [FALTA-FUENTE: tomada de la plantilla de clase; confirmar la edición]

### 1.5 Cómo está organizado
La sección 2 cuenta el sistema en general. La 3 tiene **todos los requerimientos en una sola tabla**. La 4 tiene las historias de usuario. La 5 tiene los conflictos y los modelos. La 6, la verificación y la validación. La 7, el alcance y los cambios. La 8, las evidencias.

---

## 2. Descripción general

### 2.1 El problema
En Torvesa las solicitudes de cotización llegan sobre todo al WhatsApp personal de socios e ingenieros, que pasan buena parte del día en obra. Nadie se entera a tiempo, no hay un responsable claro y cada cotización se arma casi desde cero. El historial de cada cliente se queda en el celular del vendedor que lo atendió: si ese vendedor no está o se va, el historial se pierde.

En el censo del proyecto integrador (5 personas de la gerencia y la operación, mayo de 2026):
- el 40 % revisa mensajes cada 3 o 4 horas y el 20 % solo al llegar a casa;
- 4 de 5 reciben clientes en su WhatsApp personal;
- 4 de 5 creen que el cliente «se enfría» si no se le contesta en menos de 15 minutos.

Fuente: Informe Final de TEAMSLASH, pp. 9-10, Tabla 1.

### 2.2 Perspectiva del producto
El sistema parte del **MVP TEAMSLASH**, que ya está en línea:
- formulario web en Vercel: https://teamslash-torvesa.vercel.app;
- API propia en Node.js sobre Railway, con base PostgreSQL;
- avisos en Slack con botones.

La tesis le agrega la bóveda en Obsidian, el asistente de IA y el registro verificable. Se eligió esta opción frente a un CRM comercial, una aplicación nativa o solo WhatsApp Business, porque es la única que cubre los siete objetivos del negocio (elicitación, §2.4 y §2.5).

### 2.3 Funciones principales
1. Recibir la solicitud y confirmar al cliente que lo contactarán en un máximo de 15 minutos.
2. Avisar al equipo comercial en 5 segundos o menos.
3. Que alguien tome la solicitud y se guarde la hora real del primer contacto.
4. Recordar al equipo a los 15 minutos y avisar a la gerencia a los 30 si nadie la tomó.
5. Que la gerencia asigne y reasigne solicitudes.
6. Llevar el estado de cada solicitud (Nueva, En contacto, Cotizada, Ganada, Perdida) y el motivo de pérdida.
7. Reporte de cada lunes para la gerencia.
8. Ficha del cliente con su historial, que se puede buscar.
9. Borrador de cotización con IA que una persona aprueba antes de enviar.
10. Registro de eventos con huellas para detectar alteraciones.

### 2.4 Usuarios

| Código | Usuario | Cómo usa el sistema | Lo que más le importa |
|---|---|---|---|
| INT-01 | Gerencia de Torvesa | Asigna, reasigna, lee el reporte, aprueba cuentas | Saber qué pasa con cada cliente sin preguntar a cada vendedor |
| INT-02 | Coordinadores comerciales (socios e ingenieros) | Reciben el aviso, toman la solicitud, cambian estados, muchas veces desde la obra | Enterarse a tiempo sin saturarse de mensajes |
| INT-03 | Quien cotiza | Usa las plantillas y el asistente de IA | No empezar de cero y que la IA no invente precios |
| INT-04 | Otros colaboradores | Consultan la ficha cuando el titular no está | Encontrar el historial completo |
| INT-05 | Clientes y prospectos | Llenan el formulario; sus datos se guardan | Respuesta rápida y privacidad |

Los demás interesados (equipo, tutora, Superintendencia de Protección de Datos y proveedores de plataformas) están en la elicitación, §4.2 a §4.4, con su rol, interés e influencia.

### 2.5 Restricciones

| ID | Restricción | Tipo |
|---|---|---|
| RES-01 | Construir sobre la infraestructura de TEAMSLASH (Vercel, Railway, PostgreSQL y Slack) | Tecnológica |
| RES-02 | La bóveda va en Obsidian, en archivos Markdown | Tecnológica |
| RES-03 | Registro verificable de solo agregar con huellas SHA-256 encadenadas (cada evento guarda la huella del anterior), sin cadena de bloques | Tecnológica |
| RES-07 | Conectividad limitada en obra | Del entorno |
| RES-09 | Obsidian no da permisos por usuario dentro de una bóveda | Tecnológica |
| RES-04 | Cumplir la LOPDP y su reglamento | Normativa |
| RES-05 | El documento final de la tesis se entrega el 4-ene-2027 | De proyecto |
| RES-06 | Equipo de dos estudiantes, con presupuesto limitado | De proyecto |
| RES-10 | La directora de carrera recomendó no recoger datos de personas de Torvesa sin el trámite de autorización (aviso del 2-nov). Para la tesis eso se decide en la DEC-21. Las técnicas con personas de este proyecto se hicieron con personas de fuera de Torvesa y con su consentimiento | De proyecto |

### 2.6 Supuestos y dependencias
- La gerencia de Torvesa autoriza la validación del diseño (la gestiona Diego). [FALTA-DATO: fecha de autorización]
- El volumen semanal de solicitudes es bajo pero de alto valor (antecedente). [FALTA-DATO: volumen real, PEN-03]
- Slack y el LLM siguen con sus condiciones actuales de uso y precio. El costo por consulta del borrador con IA (RQ-11) se estima con Diego antes de la v1.0. [FALTA-DATO: consultas por mes y costo por consulta]
- Los documentos que usa el borrador (ficha, plantilla y cotizaciones anteriores) se mandan al servicio de IA ya sin datos personales (RQ-21).

### 2.7 Escalabilidad prevista: servidor propio (VPS)
Hoy el prototipo corre en dos servicios administrados: el formulario en Vercel y la API con su base PostgreSQL en Railway. La siguiente fase es **pasar todo a un servidor virtual propio (VPS)**, tipo Hostinger. Esto no cambia ningún requerimiento, porque el sistema hace lo mismo y solo cambia el lugar donde corre. Por eso va aquí y en 7.1, y no en la tabla 3.2.

| Punto | Lo que se propone | Fuente |
|---|---|---|
| Plan | Hostinger KVM 1: 1 vCPU, 4 GB de RAM, 50 GB de disco y 4 TB de transferencia. Si compilar la aplicación en el servidor necesita más memoria, se sube a KVM 2 (2 vCPU y 8 GB) | hostinger.com/vps-hosting, consultada el 1-dic-2026 |
| Costo | USD 6,49 al mes con una promoción y un pago adelantado de 24 meses (USD 155,76). Al renovar sube a USD 11,99 al mes. Sin impuestos ni dominio | La misma página |
| Hoy | Vercel Hobby (USD 0) más Railway Hobby (desde USD 5 al mes) | vercel.com/pricing y railway.com/pricing, 1-dic-2026 |
| Qué se gana | Un precio fijo y previsible, todo en un solo lugar y control del servidor. Con el volumen actual **no se ahorra dinero** | Ficha `2026-12-01_ProyectoFinal_IR_Escalabilidad_VPS_v0.1.md` |
| Qué se agrega | Lo que antes hacía la plataforma pasa al equipo: parches, respaldo diario de la base fuera del servidor, entrada solo con llave, cortafuegos, certificado HTTPS que se renueve solo, monitoreo y despliegues | La misma ficha, §5 |
| Datos personales | Los centros de datos de Hostinger más cercanos están en Brasil y en EE. UU., que no figuran como países con «nivel adecuado» en lo revisado de la LOPDP (arts. 56 a 60). Lo mismo pasa hoy con Vercel, Railway, Slack y el LLM. Antes de usar datos reales se necesita una revisión legal | LOPDP, págs. 27-30 |

Pasos, en corto: contratar y elegir el centro de datos; asegurar el servidor; instalar Node, PostgreSQL y Nginx; copiar la base y comparar los registros; subir la API y el formulario; activar HTTPS; pasar las llaves a variables de entorno; probar con datos simulados; apuntar el dominio al VPS con Vercel y Railway todavía encendidos; programar los respaldos; y apagar lo anterior cuando todo funcione una o dos semanas.

---

## 3. Requisitos específicos

### 3.1 Cómo leer la tabla
- **Tipo:** F = funcional; NF-P = no funcional de producto; NF-L = no funcional de producto exigido por ley; P = de proyecto. Las restricciones tecnológicas y de calidad de servicio están en 2.5 y 3.3.
- **ISO/IEC 25010:2023:** se usan los nombres de la versión 2023. Las subcaracterísticas llevan [VERIFICAR-NORMA] hasta revisarlas en la norma.
- **MoSCoW:** es la propuesta unificada del 23-nov llevada a los 24 requerimientos. [DECIDIR-VICTOR: confirmarla con Diego]
- **Estado:**
  - Validado = lo revisó un interesado real (E7 el 22-nov, a través de las historias, o A. C. el 30-nov, con el prototipo);
  - Propuesto = todavía no lo revisó ningún interesado;
  - Postergado = no entra en esta entrega;
  - Descartado = no entra.
- **Método de verificación:** Prueba (se ejecuta y se mide), Demostración (se muestra funcionando), Inspección (se revisa el documento o el dato) o Análisis (se calcula).
- **Redacción:** [condición] + el sistema **deberá** + acción + criterio que se puede medir.
- **Sin nombres de productos:** los requerimientos dicen «mensajería instantánea», «canal del equipo» o «repositorio de conocimiento». Los productos que se usan en el prototipo (Slack, Obsidian y otros) aparecen solo en la matriz de trazabilidad, en la columna «Elemento del prototipo».

**Módulos y orden lógico.** El profe pidió agrupar por módulos y respetar el orden en que unos requerimientos habilitan a otros. Las flechas dicen qué necesita a qué:

| Módulo | Requerimientos | Necesita antes |
|---|---|---|
| M-A Captación | RQ-18 → RQ-31 → RQ-01 → RQ-26; RQ-03 | — |
| M-B Aviso y atención | RQ-02 → RQ-32; RQ-20 → RQ-25 y RQ-28 a RQ-30 → RQ-04 → RQ-24, RQ-05, RQ-06 | M-A (sin solicitud no hay aviso) |
| M-C Seguimiento y reporte | RQ-07, RQ-08 | M-B (los estados y la hora del primer contacto) |
| M-D Conocimiento y cotización | RQ-09 → RQ-13; RQ-10 → RQ-11 + RQ-12 + RQ-32 + RQ-21 | RQ-09 (sin ficha no hay borrador) |
| M-E Registro verificable | RQ-15 → RQ-16; RQ-17 | M-A y M-B (son los eventos que se registran) |
| M-F Datos personales | RQ-19 | RQ-18 |
| M-G Uso en obra | RQ-14 (Won't) | RQ-09 |
| Proyecto | RQ-22, RQ-23 | Todo lo anterior |

**Cuatro formas de leer el documento.** Según quién lo lea, como dijo el profe:
- **gerencia o cliente:** las historias de usuario (§4), en su lenguaje;
- **tutora o jurado:** esta tabla y la prioridad (§3.4);
- **programación:** la matriz de trazabilidad en la hoja de cálculo;
- **todos:** los diagramas (§5.2).

### 3.2 Tabla maestra de requerimientos

| ID | Enunciado | Tipo | ISO/IEC 25010:2023 | MoSCoW | Fuente | Estado | Criterio de verificación (método) |
|---|---|---|---|---|---|---|---|
| RQ-01 | Cuando un prospecto envíe el formulario, el sistema deberá guardar la solicitud con fecha, hora, código de cliente y canal de origen en 5 segundos o menos | F | Adecuación funcional; Eficiencia de desempeño (comportamiento temporal) | **Must** | INT-01, FNT-02, E7 | Validado | En 10 envíos de prueba hay 10 registros con hora, código y canal, y ninguno tarda más de 5 s (Prueba) |
| RQ-26 | Cuando la solicitud quede guardada, el sistema deberá mostrar al prospecto un mensaje de que un asesor lo contactará en 15 minutos o menos | F | Adecuación funcional | **Must** (va con RQ-01) | E7 | Validado | En los 10 envíos de RQ-01 aparece el mensaje, y no aparece si el guardado falla (Prueba) |
| RQ-02 | Cuando se registre una solicitud, el sistema deberá enviar un aviso **al canal del equipo comercial** con el nombre del prospecto, su empresa si la indicó, el tipo de obra, si ya está asignada y un enlace a la ficha, sin teléfono ni correo, en 5 segundos o menos en el 95 % de los casos y nunca en más de 60 segundos | F | Adecuación funcional; Eficiencia de desempeño (comportamiento temporal); Seguridad (confidencialidad) | **Must** | INT-02, SES-01, SES-02, E7 | Validado | Al menos 19 de 20 avisos llegan en 5 s o menos, ninguno pasa de 60 s, y en los 20 el enlace abre la ficha correcta y no aparece el teléfono (Prueba) |
| RQ-03 | El sistema deberá permitir registrar desde el celular una solicitud que llegó por mensajería instantánea o por teléfono, con los mismos campos mínimos del formulario y la hora real de llegada | F | Adecuación funcional; Capacidad de interacción (operabilidad) | Should | INT-02, SES-01 | Propuesto | Registro completo en 1 minuto o menos (Demostración) |
| RQ-04 | Cuando un integrante del equipo tome una solicitud, el sistema deberá dejarlo como su único responsable y registrar la toma con fecha y hora; si otra persona ya la tomó, deberá mostrar quién la tiene y no cambiar el responsable | F | Adecuación funcional | **Must** | INT-01, SES-05, E7 | Validado | En 10 pruebas ninguna solicitud queda con dos responsables (Prueba) |
| RQ-05 | El sistema deberá registrar el estado de cada solicitud con los valores Nueva, En contacto, Cotizada, Ganada y Perdida, y guardar cada cambio con fecha, hora y responsable | F | Adecuación funcional | Should | INT-01, FNT-02 | Propuesto | Cada cambio de estado queda con fecha, hora y responsable (Prueba) |
| RQ-06 | Cuando una solicitud cumpla 15 minutos sin primer contacto registrado (RQ-24), el sistema deberá enviar una sola vez un recordatorio al equipo comercial; si a los 30 minutos sigue sin primer contacto, deberá avisar una sola vez a la gerencia | F | Adecuación funcional | Should | INT-01, SES-01, E7, **SC-02** | Validado | El recordatorio sale entre el minuto 15 y el 16; el aviso a la gerencia sale entre el 30 y el 31; ninguno sale si el primer contacto se registró antes; una solicitud asignada pero sin contacto sí recibe el recordatorio al minuto 15 (Prueba) |
| RQ-07 | Cuando el responsable marque una solicitud como Perdida, el sistema deberá exigir un motivo elegido de una lista cerrada | F | Adecuación funcional | Should | INT-01, SES-01 | Propuesto | No se puede guardar Perdida sin motivo (Prueba). [FALTA-DATO: lista de motivos de Torvesa, PEN-07] |
| RQ-08 | El sistema deberá generar cada lunes a las 08:00 un reporte de la semana anterior (de lunes 00:00 a domingo 23:59, hora de Ecuador) con las solicitudes, la mediana del tiempo de primer contacto, los estados y los motivos de pérdida | F | Adecuación funcional | Could | INT-01 | Propuesto | Los datos del reporte coinciden con el registro de esa semana, y una solicitud del domingo 23:58 entra en ella (Inspección) |
| RQ-09 | El repositorio de conocimiento deberá tener una ficha por cliente, con código, quién lo atendió, estado, paquetes o tipo de obra de interés, solicitudes, cotizaciones, dudas u objeciones y próximo seguimiento | F | Adecuación funcional (completitud) | Should | INT-01, FNT-01, E7 | Validado | Cada cliente del registro tiene ficha y código con esos campos (Inspección) |
| RQ-10 | El repositorio de conocimiento deberá tener una plantilla de cotización por cada tipo de obra | F | Adecuación funcional | Could | INT-03, FNT-01 | Validado | Una plantilla por tipo de obra del catálogo (Inspección). [FALTA-DATO: catálogo de tipos de obra de Torvesa] |
| RQ-11 | Cuando el usuario pida un borrador, el asistente deberá armarlo con la ficha, la plantilla y las cotizaciones anteriores, sin precios, e indicar qué documentos usó | F | Adecuación funcional | Could [DECIDIR-VICTOR] | INT-03, FNT-01 | Validado | En 5 casos de prueba cada borrador cita al menos un documento de la bóveda (Prueba) |
| RQ-12 | El sistema deberá impedir que un borrador del asistente se envíe al cliente sin la aprobación de una persona | NF-P | Seguridad (integridad) [VERIFICAR-NORMA] | Could (entra sí o sí junto con RQ-11) | INT-03, SES-03, E7 | Validado | Ningún envío sin la acción explícita del usuario (Demostración) |
| RQ-27 | Cuando una persona apruebe un borrador, el sistema deberá guardar quién lo aprobó y cuándo | NF-P | Seguridad (responsabilidad) [VERIFICAR-NORMA] | Could (va con RQ-12) | INT-01, E7 | Validado | En 5 aprobaciones de prueba el historial muestra la cuenta y la hora (Prueba) |
| RQ-13 | El sistema deberá permitir a un usuario autorizado buscar un cliente por código, nombre o tipo de obra y mostrar su historial | F | Adecuación funcional; Capacidad de interacción | Should | INT-04, E7 | Validado | En el caso CP-02, un colaborador que no atendió al cliente encuentra su historial en 2 minutos o menos y responde bien al menos 4 de 5 preguntas sobre él (Prueba) |
| RQ-14 | La aplicación del celular deberá mostrar sin conexión las fichas ya sincronizadas y subir los cambios en menos de 1 minuto al volver la señal | NF-P | Fiabilidad (disponibilidad) | Won't | INT-02, SES-01 | Postergado | 5 de 5 fichas se abren en modo avión, y 5 de 5 cambios hechos sin señal se suben en menos de 1 minuto al volver la señal (Demostración) |
| RQ-15 | El sistema deberá guardar cada evento (solicitud, toma, asignación, cambio de estado y cotización enviada) en un registro de solo agregar, de modo que ningún evento se pueda cambiar ni borrar sin que la verificación de RQ-16 lo detecte (la técnica está en RES-03) | F | Seguridad (integridad, no repudio) [VERIFICAR-NORMA] | Should | INT-01, FNT-10 | Propuesto | Los 5 tipos de evento quedan en el registro y ninguno se puede editar ni borrar desde la aplicación (Inspección) |
| RQ-16 | El sistema deberá verificar la integridad del registro y señalar cada evento alterado | F | Seguridad (integridad) | Should | FNT-01 | Propuesto | El 100 % de las alteraciones simuladas se detecta (M5) (Prueba) |
| RQ-17 | El registro verificable deberá contener solo huellas y códigos, sin datos personales | NF-L | Seguridad (confidencialidad) | Should (entra junto con RQ-15) | INT-08, FNT-08 | Propuesto | Al revisar el registro no aparece ningún dato personal (Inspección) |
| RQ-18 | El formulario deberá pedir el consentimiento del prospecto, con un enlace al aviso de privacidad, antes de enviar, y guardar la fecha y la versión del aviso aceptado | NF-L | Seguridad (confidencialidad) | **Must** | INT-08, FNT-08, E7 | Validado | De 10 envíos sin marcar la casilla no pasa ninguno; los 10 con casilla guardan fecha y versión (Prueba) |
| RQ-19 | El sistema deberá eliminar o anonimizar los datos personales de los prospectos perdidos al cumplirse el plazo de conservación que fije la gerencia | NF-L | Seguridad (confidencialidad) | Should | INT-08, FNT-08 | Propuesto | Procedimiento probado con un prospecto de prueba (Demostración). [FALTA-DATO: plazo, PEN-04] |
| RQ-20 | El sistema deberá dar acceso solo a cuentas individuales autorizadas por la gerencia y asociar cada acción a la cuenta que la hizo; una cuenta desactivada no puede entrar | NF-P | Seguridad (autenticidad, responsabilidad) [VERIFICAR-NORMA] | **Must** | INT-01, RES-09, E7 | Validado | Ninguna cuenta compartida; 10 de 10 acciones de prueba con su cuenta (Inspección y Prueba) |
| RQ-21 | Antes de consultar al servicio de IA, el asistente deberá identificar al cliente solo por su código y quitar nombres, teléfonos y correos de todo el texto que envíe, incluida la descripción que escribió el prospecto | NF-L | Seguridad (confidencialidad) | Could (entra sí o sí junto con RQ-11) | INT-08, SES-04 | Validado | En 10 consultas al LLM ninguna lleva datos personales, incluidas 3 con el dato en la descripción (Inspección) |
| RQ-22 | El sistema deberá alcanzar un puntaje SUS de 68 o más entre sus usuarios al final de la validación | NF-P | Capacidad de interacción | Won't | INT-02, FNT-14 | Postergado: el cuestionario SUS recoge datos de personas (RES-10); se propone cambiarlo por una evaluación heurística [DECIDIR-VICTOR: DEC-21] | Puntaje SUS ≥ 68 (Análisis) |
| RQ-23 | La validación del diseño en operación experimental controlada deberá durar dos semanas con solicitudes reales de Torvesa | P | — | Should | INT-07, FNT-01 | Propuesto: depende de la DEC-21 y de la autorización de Torvesa | Registro completo de las dos semanas (Inspección). [FALTA-DATO: fechas nuevas] |
| RQ-24 | Cuando el responsable registre que logró hablar con el cliente, el sistema deberá guardar esa hora como la del primer contacto y el canal usado (llamada, mensajería instantánea o correo); un intento sin respuesta queda en el historial y no cuenta como contacto | F | Adecuación funcional (corrección) | **Must** | INT-06 (Diego, 2-nov), E7 | Validado | En 10 pruebas se guardan hora y canal, y un intento sin respuesta no cierra la espera (Prueba) |
| RQ-25 | El sistema deberá permitir que la gerencia asigne una solicitud a un asesor y registrar quién la asignó y cuándo | F | Adecuación funcional | Should | E7, **SC-01** | Validado | En 5 asignaciones de prueba queda el autor y la hora (Prueba) |
| RQ-28 | El sistema deberá permitir que la gerencia reasigne una solicitud a otro asesor y registrar quién la reasignó y cuándo | F | Adecuación funcional | Should | E7, **SC-01** | Validado | En 5 reasignaciones de prueba queda el autor y la hora (Prueba) |
| RQ-29 | El sistema deberá impedir que una cuenta de asesor reasigne solicitudes | NF-P | Seguridad (responsabilidad) [VERIFICAR-NORMA] | Should | E7, **SC-01** | Validado | Una cuenta de asesor no ve la opción ni puede reasignar por enlace directo (Prueba) |
| RQ-30 | Cuando la gerencia desactive una cuenta, el sistema deberá pasar las solicitudes abiertas de esa cuenta a una lista para reasignar | F | Adecuación funcional | Should | E7, **SC-01** | Validado | Al desactivar una cuenta con 3 solicitudes abiertas, las 3 aparecen en la lista (Prueba) |
| RQ-31 | El formulario deberá impedir el envío si faltan el tipo de obra o la descripción del proyecto, e indicar cuál falta | F | Adecuación funcional; Capacidad de interacción (protección contra errores) [VERIFICAR-NORMA] | Should | A. C., **SC-05** | Validado | De 10 envíos de prueba sin tipo de obra o sin descripción no pasa ninguno, y en los 10 se indica el campo (Prueba) |
| RQ-32 | Cuando falle el aviso al canal del equipo, el sistema deberá reintentarlo hasta 3 veces en los 2 minutos siguientes; si sigue fallando, deberá dejar la solicitud en una lista de avisos pendientes visible para el equipo, sin publicar el mismo aviso dos veces | F | Fiabilidad (tolerancia a fallos) | Should | Revisión J. S. M. A. (DEF-09) | Propuesto | Con el canal caído en 5 pruebas, las 5 solicitudes quedan en la lista; al volver el canal, cada aviso sale una sola vez (Prueba) |

**Resumen:**
- 32 requerimientos: 21 funcionales, 10 no funcionales de producto (4 de ellos exigidos por ley) y 1 de proyecto. En la v0.1 eran 25: RQ-01, RQ-12 y RQ-25 se dividieron (DEF-01, DEF-12 y DEF-10): conservan su número y las partes nuevas son RQ-26 a RQ-30. Se agregaron RQ-31 (SC-05) y RQ-32 (DEF-09). Sin letras en los ID, por la regla de clase de un solo formato.
- MoSCoW: 7 Must (RQ-01 y RQ-31 salen del mismo Must de la v0.1, así que siguen siendo los mismos seis temas de 3.4), 17 Should, 6 Could y 2 Won't.
- Por estado: 20 validados, 10 propuestos y 2 postergados.

### 3.3 Restricciones de calidad de servicio (qué tan bien)

| Requerimiento | Qué se mide | Peor aceptable | Meta | Ideal |
|---|---|---|---|---|
| RQ-02 | Segundos entre el registro y el aviso | Ningún aviso pasa de 60 s | El 95 % en ≤ 5 s (el antecedente midió 3,2 s en promedio) | ≤ 1 s |
| RQ-06 y RQ-24 (M1) | Mediana de minutos hasta el primer contacto | Igual a la línea base | < 15 min (meta de diseño, no un estándar de la literatura) | < 5 min |
| RQ-13 (M4) | Minutos para encontrar el historial de un cliente ajeno | Igual a la línea base | ≤ 2 min | ≤ 30 s |
| RQ-16 (M5) | Alteraciones detectadas | 100 % (una sola alteración sin detectar es incumplimiento) | 100 % | 100 % |

Fuente: elicitación, §11.5. En la v0.2 se unificaron los umbrales de RQ-02 y RQ-16 con su criterio de verificación (DEF-04 y DEF-05): «peor aceptable» es el límite que, si se pasa, el requerimiento no se cumple.

### 3.4 Prioridad: por qué estos seis son Must
La regla del Agile Business Consortium (s. f.) es que los Must no pasen del 60 % del esfuerzo. Además, un Must no puede depender de algo con menor prioridad. Los Must suman **40 de 130 horas (30,8 %)**, contando solo los 10 requerimientos del Deber 1, que son los que tienen horas.

| Must | Por qué no puede faltar |
|---|---|
| RQ-01 y RQ-31 Registro y confirmación | Sin el registro no hay hora de llegada y no se puede medir M1 |
| RQ-02 Aviso | Es lo que permite llamar al cliente a tiempo, que es el problema central |
| RQ-04 Toma con responsable único | Hoy dos asesores pueden llamar al mismo cliente (E7); sin responsable no hay seguimiento |
| RQ-24 Hora del primer contacto | Es el dato de M1; sin él solo se sabe cuándo llegó la solicitud |
| RQ-18 Consentimiento | Lo exige la LOPDP: sin permiso no se pueden guardar los datos del cliente |
| RQ-20 Cuentas individuales | RQ-04 tiene que saber **quién** tomó la solicitud, así que no puede quedar en una prioridad menor (argumento de Diego, 23-nov) |

RQ-09 y RQ-13 (historial) quedan en Should, porque el borrador con IA (RQ-11), que es lo que los necesita, está en Could. [DECIDIR-VICTOR: para la **tesis**, RQ-11 y RQ-15 son parte del objetivo general aprobado; esta priorización vale para la entrega de la asignatura]

### 3.5 Equivalencias entre numeraciones

| Tesis (RQ) | Deber 1 | Deber 2 (HU) | Caso de uso |
|---|---|---|---|
| RQ-01 y RQ-31 | RF-01 | HU-01 | CU-01 |
| RQ-31 | — | HU-01 (SC-05) | CU-01 |
| RQ-02 | RF-02 | HU-02 | CU-02 |
| RQ-32 | — | HU-02 (criterio de caída) | CU-02 |
| RQ-03 | — | — | CU-03 |
| RQ-04 y RQ-24 | RF-03 | HU-03 | CU-04 |
| RQ-05 | — (va en HT-01) | HT-01 | CU-04 |
| RQ-06 | RF-04 | HU-04 | CU-10 |
| RQ-07 y RQ-08 | — | — | CU-04, CU-07 |
| RQ-09 y RQ-13 | RF-05 | HU-05 | CU-06 |
| RQ-10, RQ-11, RQ-12 y RQ-32 | RF-06 | HU-06a, HU-06b y HU-06c | CU-05 |
| RQ-14 | RNF-04 | — (Won't) | CU-06 |
| RQ-15, RQ-16 y RQ-17 | — | — | CU-12, CU-08 |
| RQ-18 | RNF-01 | HU-07 | CU-01 |
| RQ-19 | — | — | CU-11 |
| RQ-20 | RNF-03 | HU-08 | CU-09 |
| RQ-21 | RNF-02 | Criterio 2 de HU-06a | CU-05 |
| RQ-22 y RQ-23 | — | — | — |
| RQ-25 y RQ-28 a RQ-30 | — | HU-09 (de Victor) | CU-13 |

Ojo: la HU-09 de Diego (aprobación del borrador) **no es** la HU-09 de Victor (asignación). En esta SRS la de Diego equivale a HU-06c.

---

## 4. Historias de usuario

Plantilla de Cohn (2004): rol, funcionalidad y beneficio. Los puntos usan la serie 1, 2, 3, 5, 8 y 13, comparando las historias entre sí, con HU-07 como referencia de 2 puntos. Todas incluyen los cambios que salieron de la validación con E7 del 22-nov.

**HU-01 · Envío del pedido desde la web**: RQ-01, RQ-26 y RQ-31, 3 puntos (2 + 1 de SC-05), prioridad alta.
- Como prospecto, quiero enviar mi pedido de cotización desde la web y ver que quedó recibido, para no tener que llamar a preguntar si llegó.
- **Dado** que lleno los campos obligatorios y marco el consentimiento, **cuando** envío, **entonces** la solicitud queda guardada con fecha, hora, código y canal de origen en 5 s o menos, y veo que un asesor me contactará en 15 minutos o menos.
- **Dado** un campo obligatorio vacío, incluidos el tipo de obra y la descripción del proyecto (RQ-31), **cuando** intento enviar, **entonces** el formulario me dice cuál falta y no envía nada.

**HU-02 · Aviso de solicitud nueva**: RQ-02 y RQ-32, 3 puntos, alta.
- Como coordinador comercial, quiero recibir un aviso en el canal del equipo en 5 s o menos, para llamar al cliente antes de que busque otra constructora.
- **Dado** que se registró una solicitud, **cuando** pasan 5 s, **entonces** el aviso ya está en el canal con el nombre, la empresa, el tipo de obra, si está asignada y el enlace a la ficha, en al menos 19 de 20 pruebas.
- **Dado** un aviso, **cuando** abro el enlace, **entonces** se abre la ficha de esa solicitud y no la de otra.
- **Dado** que el servicio de mensajería no responde, **cuando** se envía el aviso, **entonces** el formulario igual confirma al prospecto, el sistema reintenta hasta 3 veces y, si sigue fallando, la solicitud queda en la lista de avisos pendientes.
- **Dado** un aviso pendiente, **cuando** el servicio vuelve, **entonces** el aviso se publica una sola vez.
- **Dado** un aviso publicado, **cuando** alguien del equipo lo lee, **entonces** no ve el teléfono ni el correo del prospecto.

**HU-03 · Toma de la solicitud**: RQ-04 y RQ-24, 3 puntos, alta.
- Como coordinador comercial, quiero tomar una solicitud e indicar por qué canal contacté al cliente, para que el equipo sepa que ya está atendida.
- **Dada** una solicitud sin responsable, **cuando** la tomo al lograr hablar con el cliente y elijo el canal, **entonces** quedo como único responsable y esa hora se guarda como la del primer contacto.
- **Dada** una solicitud que ya tomó otra persona, **cuando** intento tomarla, **entonces** veo quién la tiene y no cambia el responsable.
- **Dado** que pulso «Tomar» sin elegir el canal, **cuando** confirmo, **entonces** no se guarda nada y se me pide el canal.
- **Dado** que llamé y no contestó, **cuando** registro el intento, **entonces** la solicitud sigue sin atender y el intento queda en el historial.

**HU-04 · Recordatorio a los 15 minutos**: RQ-06, 2 puntos, media.
- Como gerente, quiero que una solicitud sin atención se le recuerde primero al equipo y me llegue a mí solo si sigue sin atención, para que la tome a tiempo quien esté disponible.
- **Dada** una solicitud sin primer contacto registrado, **cuando** llega al minuto 15, **entonces** sale un recordatorio al equipo antes del minuto 16, sin mencionar a la gerencia.
- **Dado** que ya salió el recordatorio y sigue sin primer contacto, **cuando** llega al minuto 30, **entonces** se avisa a la gerencia una sola vez.
- **Dada** una solicitud con primer contacto registrado antes del minuto 15, **cuando** llega el minuto 15, **entonces** no sale ningún recordatorio.
- **Dada** una solicitud asignada a un asesor que todavía no habló con el cliente, **cuando** llega el minuto 15, **entonces** sí sale el recordatorio.

**HU-05 · Historial del cliente**: RQ-09 y RQ-13, 5 puntos, media.
- Como colaborador que no atendió a un cliente, quiero buscarlo y ver su historial, para retomar la atención sin preguntarle todo de nuevo.
- **Dado** un cliente con dos solicitudes y una cotización, **cuando** lo busco por nombre, **entonces** su ficha muestra las tres en orden de fecha, con quién lo atendió, el estado, sus objeciones y el próximo seguimiento.
- **Dado** un código que no existe, **cuando** lo busco, **entonces** el sistema dice que no hay coincidencias, sin error.
- **Dado** el caso CP-02, **cuando** busco a un cliente ajeno, **entonces** encuentro su historial en 2 minutos o menos y respondo bien al menos 4 de 5 preguntas.

**HU-06 · Borrador de cotización (épica, 13 puntos), dividida en tres:**
- **HU-06a** (RQ-10, RQ-11 y RQ-21; 5 puntos)
  - Como encargado de cotizar, quiero un borrador con la plantilla del tipo de obra, para tener lista la estructura.
  - **Dado** un cliente con tipo de obra, **cuando** pido el borrador, **entonces** se genera en menos de 1 minuto y sin precios.
  - **Dado** que el cliente escribió su teléfono en la descripción, **cuando** se arma la consulta, **entonces** al servicio de IA solo llega el código.
- **HU-06b** (RQ-11; 2 puntos)
  - Como encargado de cotizar, quiero ver qué documentos usó el asistente, para comprobar de dónde sale cada dato.
  - **Dado** un borrador, **cuando** lo abro, **entonces** veo la lista de documentos con enlace.
  - **Dado** un cliente sin cotizaciones anteriores, **cuando** pido el borrador, **entonces** el borrador lo dice y usa solo la plantilla.
- **HU-06c** (RQ-12 y RQ-32; 3 puntos)
  - Como gerente, quiero que ningún borrador llegue al cliente sin aprobación, para que la IA no envíe precios ni datos equivocados.
  - **Dado** un borrador sin aprobar, **cuando** alguien intenta enviarlo, **entonces** se pide la aprobación y no se envía nada.
  - **Dado** un borrador aprobado, **cuando** reviso su historial, **entonces** aparece quién lo aprobó y cuándo.

**HU-07 · Consentimiento del prospecto**: RQ-18, 2 puntos, alta.
- Como prospecto, quiero saber para qué se usarán mis datos y aceptarlo antes de enviar, para decidir si los comparto.
- **Dada** la casilla sin marcar, **cuando** intento enviar, **entonces** no se envía y se me indica que debo aceptar.
- **Dado** que la marco, **cuando** envío, **entonces** se guardan la fecha y la versión del aviso aceptado.

**HU-08 · Cuentas individuales**: RQ-20, 3 puntos, media.
- Como gerente, quiero que cada persona entre con su propia cuenta, para saber quién atendió cada solicitud.
- **Dada** una cuenta que no está en la lista aprobada, **cuando** intenta entrar, **entonces** se rechaza.
- **Dada** una cuenta desactivada, **cuando** intenta entrar, **entonces** se rechaza.
- **Dadas** 10 acciones de prueba, **cuando** reviso el registro, **entonces** las 10 tienen la cuenta de quien las hizo.

**HU-09 · Asignación y reasignación por la gerencia (nueva, SC-01)**: RQ-25 y RQ-28 a RQ-30, 3 puntos, media.
- Como gerente, quiero asignar una solicitud a un asesor y reasignarla si no está disponible, para que ningún cliente espere por alguien que está en obra.
- **Dada** una solicitud sin atender, **cuando** la asigno, **entonces** aparece asignada en la ficha y en el aviso, y la hora del primer contacto se guarda solo cuando el asesor habla con el cliente.
- **Dada** una solicitud asignada a alguien no disponible, **cuando** la reasigno, **entonces** queda registrado quién la reasignó y cuándo.
- **Dada** una cuenta de asesor, **cuando** intenta reasignar, **entonces** el sistema no lo permite.
- **Dada** una cuenta que se desactiva, **cuando** se desactiva, **entonces** sus solicitudes abiertas pasan a una lista para reasignar.

### 4.1 Revisión INVEST

| HU | I | N | V | E | S | T | Observación |
|---|---|---|---|---|---|---|---|
| HU-01 | Parcial | Sí | Sí | Sí | Sí | Sí | Necesita el consentimiento de HU-07; se prueba con la casilla marcada |
| HU-02 | Parcial | Sí | Sí | Sí | Sí | Sí | Necesita una solicitud registrada; se prueba con una cargada a mano |
| HU-03 | Parcial | Sí | Sí | Sí | Sí | Sí | Se toma desde el aviso de HU-02 |
| HU-04 | Parcial | Sí | Sí | Sí | Sí | Sí | Usa la hora del primer contacto de HU-03 |
| HU-05 | Sí | Sí | Sí | Sí | Sí | Sí | — |
| HU-06 | Sí | Sí | Sí | Parcial | **No** | Sí | Pide tres cosas a la vez y no cabe en un sprint: se trata como épica y se divide |
| HU-06a | Sí | Sí | Sí | Sí | Sí | Sí | — |
| HU-06b | Parcial | Sí | Sí | Sí | Sí | Sí | Muestra los documentos del borrador de HU-06a |
| HU-06c | Sí | Sí | Sí | Sí | Sí | Sí | Se prueba con un borrador cargado a mano |
| HU-07 | Sí | Sí | Sí | Sí | Sí | Sí | — |
| HU-08 | Sí | Sí | Sí | Sí | Sí | Sí | La lista de cuentas la aprueba la gerencia |
| HU-09 | Parcial | Sí | Sí | Sí | Sí | Sí | Necesita las cuentas de HU-08; se prueba con dos cuentas de prueba |

Las «Parcial» en la I no se fuerzan a separarse: el flujo va del registro al aviso y del aviso a la toma, y el orden de los sprints respeta esa cadena (Deber 2, Tabla 15).

---

## 5. Análisis

### 5.1 Conflictos y cómo se resolvieron

| ID | En conflicto | Quiénes | Qué pasaba | Cómo se resolvió | Estado |
|---|---|---|---|---|---|
| **CON-06** | Avisar a la gerencia a los 15 minutos | INT-01 (control) frente a INT-02 (presión sobre el equipo en obra) | La gerencia quiere enterarse; el equipo no quiere sentirse vigilado por cada demora | E7 (22-nov) dijo que los 15 min son «totalmente realistas», pero que el aviso debe ir **primero al equipo** y después a la gerencia. Queda: equipo a los 15 min y gerencia a los 30. Se descartó la reasignación automática (alternativa c): la reasignación la hace la gerencia a mano (RQ-25). Los 30 minutos los propuso el equipo, porque E7 no dio una cifra | **Resuelto** con evidencia (acta del 22-nov). Falta confirmarlo con Torvesa |
| **CON-07** | Cuántos Must | Victor (4 Must: 30 h, 23,1 %) frente a Diego (6 Must: 54 h, 50 %) | Cada uno priorizó distinto en su Deber 1 | Se aplicó la regla de dependencias de clase: un Must no puede depender de algo menos prioritario. RQ-04 necesita saber quién toma la solicitud, así que **las cuentas (RQ-20) suben a Must**. El historial queda en Should porque el borrador con IA es Could. Resultado: 5 Must del Deber 1 (40 h, 30,8 %), por debajo del 60 % | **Resuelto** como propuesta [DECIDIR-VICTOR: confirmar con Diego] |
| **CON-08** | Teléfono en el aviso de Slack | E7 (rapidez) frente a INT-08 (LOPDP: minimizar datos en servicios externos) | E7 pidió el teléfono en el aviso para llamar más rápido | No se acepta: el teléfono queda en la ficha, a un clic. Ver SC-03 | **Resuelto** (rechazado) |
| **CON-09** | Quién asigna la solicitud | E7 (el jefe asigna a mano según la carga, SC-01) frente a A. C. (asignación automática por centro de costos, SC-06) | Dos usuarios representativos piden formas distintas de asignar | Se mantiene la asignación manual de la gerencia (RQ-25): en un equipo comercial pequeño la carga cambia cada día y no hay áreas fijas por cliente. La automática se aplaza (SC-06) | **Resuelto** (30-nov). Falta confirmarlo con Torvesa |
| **CON-10** | Plazo del primer aviso | E7 (15 min es «totalmente realista» en ventas) frente a A. C. (15 min es presión; en compras el plazo es de unas 48 h) | El plazo depende del proceso: un prospecto que pide cotización puede irse con la competencia; un requerimiento interno de compras no | RQ-06 se mantiene en 15 y 30 min porque el sistema atiende solicitudes **comerciales** de clientes externos. Se declara que la meta no aplica a procesos de compras | **Resuelto** (30-nov) con la evidencia de las dos sesiones |
| CON-01 | Estados de la solicitud | INT-01, INT-02 | El MVP usaba otros nombres (Cerrado = Ganada, Archivado = Perdida) | Se adoptan los cinco estados del negocio (RQ-05), y la historia técnica HT-01 une los nombres en el código | Resuelto por el equipo; falta confirmarlo con Torvesa |
| CON-02 | Canal de ingreso | INT-05, INT-02 | Los clientes escriben al WhatsApp personal y el MVP pide el formulario | Propuesta: registro manual rápido más enlace al formulario (RQ-03). La integración oficial con WhatsApp se posterga | Abierto: sin validar con usuarios |
| CON-03 | Control de la gerencia frente a la privacidad | INT-01, INT-02, INT-05 | Registrar quién atendió puede sentirse como vigilancia | Registro con huellas y códigos (RQ-17) y reportes agregados | Abierto: sin validar con usuarios |
| CON-04 | Dónde se guardan los datos | Informe Final (Google Sheets) frente al pitch (PostgreSQL) | Dos documentos decían cosas distintas | Diego lo confirmó el 2-nov: PostgreSQL | **Cerrado** |
| CON-05 | IA en la nube frente a protección de datos | INT-05, INT-08 | Las fichas tienen datos personales | Al LLM solo van códigos (RQ-21) y todo borrador lo revisa una persona (RQ-12). E7 confirmó que no confiaría sin revisión humana | Resuelto en el diseño. Falta definir con la tutora quién es el responsable del tratamiento (PEN-05) |

### 5.2 Modelos de análisis

| Modelo | Archivo | Qué muestra |
|---|---|---|
| Diagrama de casos de uso (CU-01 a CU-12) | `07_Flujos_Diseno/2026-10-31_Casos_Uso_v0.1.png` | Actores (prospecto, coordinador, quien cotiza, gerencia, Slack, LLM y reloj) y sus casos |
| Caso de uso CU-13 «Asignar y reasignar solicitud» (SC-01) | `07_Flujos_Diseno/2026-12-01_CU-13_v0.1.png` | La gerencia asigna, reasigna y recibe la lista de una cuenta desactivada; el asesor no puede reasignar |
| Diagrama de cebolla de los interesados | `07_Flujos_Diseno/2026-12-01_Cebolla_Interesados_v0.1.png` | Del centro hacia afuera: el sistema, quienes lo usan, la empresa y los de afuera que lo afectan |
| Modelo conceptual del dominio | `07_Flujos_Diseno/2026-10-31_Modelo_Conceptual_v0.1.png` | Cliente, Solicitud, Asignación, Cambio de estado, Cotización, Plantilla, Evento y Huella. Los datos personales viven solo en la ficha |
| Proceso actual (AS-IS) en BPMN | `07_Flujos_Diseno/2026-10-25_AS-IS_v0.1.png` | Cinco puntos donde se pierde tiempo o información: espera, asignación informal, cotización desde cero, seguimiento de memoria e historial en celulares |
| Proceso con el sistema (TO-BE) en BPMN | `07_Flujos_Diseno/2026-11-04_TO-BE_v0.1_parte1.png`, `_parte2.png` y `_parte3.png` | El flujo con el sistema, en tres partes |

En el PDF va al menos el diagrama de casos de uso, con una línea que explique cómo leerlo.

---

## 6. Verificación y validación

### 6.1 Revisión formal por un compañero de otra tesis (verificación)
**Hecha** sobre la v0.1. La verificación que hizo Diego en el Deber 2 no cuenta para este requisito, porque es de la misma tesis; queda como antecedente.

| Campo | Registro |
|---|---|
| Revisor | J. S. M. A., estudiante de la UPS; su tesis es «Jarvis: gestión de talento humano en pequeñas empresas» |
| Fecha y duración | 30-nov-2026, unos 30 minutos (el formulario decía «aproximadamente 5»; el revisor lo corrigió el 1-dic) |
| Lista de verificación usada | 20 preguntas: las 10 características de un buen requerimiento de la ISO/IEC/IEEE 29148, las 7 que pidió el profe en clase y 3 sobre el documento completo |
| Qué revisó | La tabla 3.2 (RQ-01 a RQ-25) y las historias de la sección 4 |
| Resultado | 12 defectos: 6 de gravedad alta, 5 media y 1 baja según el revisor. El equipo los contrastó con la SRS: 11 son válidos y 1 lo es en parte (DEF-06). El 1-dic el revisor confirmó que los 12 quedaron corregidos y autorizó usar sus iniciales y el tema de su tesis |

| Defecto | Requerimiento | Pregunta que falla | Qué encontró | Corrección en la v0.2 | Estado |
|---|---|---|---|---|---|
| DEF-01 (M) | RQ-01 | 2, 4 | Registro y mensaje son dos resultados; la prueba solo mide el registro | Se divide en RQ-01 (registro) y RQ-26 (mensaje), cada uno con su prueba | Corregido y confirmado |
| DEF-02 (M) | RQ-08 | 3, 6 | «Semana» no tiene inicio ni fin | Semana de lunes 00:00 a domingo 23:59; reporte el lunes a las 08:00 | Corregido y confirmado |
| DEF-03 (M) | RQ-14 | 4 | La prueba no mide la subida de cambios al volver la señal | Se agrega esa prueba; RQ-14 sigue postergado | Corregido y confirmado |
| DEF-04 (A) | RQ-02 / 3.3 | 12 | «Máximo 5 s», la prueba acepta 1 de 20 fuera y 3.3 acepta 60 s | Enunciado: 95 % en 5 s o menos y nunca más de 60 s; 3.3 igual | Corregido y confirmado |
| DEF-05 (A) | RQ-16 / 3.3 | 12 | «< 100 %» como peor valor no tiene límite | Peor aceptable = 100 % | Corregido y confirmado |
| DEF-06 (A; el equipo lo baja a M) | RQ-11 / RQ-21 | 5, 15, 19 | El borrador usa documentos, pero al servicio solo llegan códigos | RQ-21 se reescribe: el cliente va solo por código y se quitan los datos personales de todo el texto; el costo por consulta queda en 2.6 | Corregido (el costo por consulta queda como supuesto en 2.6) |
| DEF-07 (A) | RQ-06 / HU-04 | 13 | El disparo es «sin primer contacto» y la prueba dice «se tomó» | Los dos usan el primer contacto de RQ-24; se agrega la prueba de una solicitud asignada sin contacto | Corregido y confirmado |
| DEF-08 (M) | RQ-15 / RES-03 | 7 | El requerimiento dice cómo enlazar las huellas | RQ-15 dice qué se espera (ningún cambio sin que se detecte); el encadenamiento pasa a RES-03 | Corregido y confirmado |
| DEF-09 (A) | RQ-02 / HU-02 | 6, 14, 18 | Si falla el canal, nadie recupera el aviso | Nuevo RQ-32: reintento, lista de avisos pendientes y sin duplicados | Corregido y confirmado |
| DEF-10 (M) | RQ-25 | 2, 9 | Junta cuatro reglas y el sujeto es la gerencia | Se divide en RQ-25 y RQ-28 a RQ-30, redactados desde el sistema | Corregido y confirmado |
| DEF-11 (B) | HU-02 | 17 | El escenario de caída nombra Slack | «El servicio de mensajería» | Corregido y confirmado |
| DEF-12 (M) | RQ-12 | 2 | Junta el bloqueo y el registro de quién aprobó | Se divide en RQ-12 y RQ-32 | Corregido y confirmado |

**Segunda revisión (M. C., tesis sobre agendamiento de citas en una clínica de fisioterapia):** devolvió el formulario el 30-nov, pero las respuestas se contradicen (marcó «No» en 15 preguntas sin decir qué falla y no anotó ningún defecto). Se le pidió corregirlo. [FALTA-DATO: formulario corregido] Sus dos comentarios ya se tomaron en cuenta: RQ-14 y RQ-22 aportan poco al alcance actual (los dos están en Won't) y faltan datos para cerrar la trazabilidad (son los [FALTA-DATO] que quedan).

### 6.2 Validación de las historias con E7 (22-nov-2026, ya hecha)
- **Cómo:** entrevista semiestructurada con cuestionario escrito y recorrido guiado de las historias, por Microsoft Teams, de 19:45 a 20:20 (35 min).
- **Quiénes:** C. A. R. S. (jefe de equipo de ventas y asesor comercial de otra empresa del sector), Victor y Diego.
- **Resultado:** de 16 frases, marcó 10 «No» y 6 «En parte». La pregunta era «¿así trabajan hoy?», y hoy todo lo hacen a mano por Slack, WhatsApp y llamadas. En los comentarios aprobó las funciones y pidió ajustes.
- **Lo que cambió:**
  - la definición de «atendido» (RQ-24);
  - la asignación por la gerencia (RQ-25);
  - el aviso escalonado a los 15 y 30 min (RQ-06);
  - los campos del aviso (RQ-02) y de la ficha (RQ-09);
  - el mensaje de los 15 minutos al cliente (RQ-01).
- **Evidencia:** cuestionario y acta firmados con FirmaEC; en el anexo van solo las iniciales.

### 6.3 Validación del prototipo navegable (30-nov-2026, hecha)
- **Prototipo:** el formulario de Diego (https://teamslash-torvesa.vercel.app) y el prototipo navegable de pantallas V-01 a V-09, con datos ficticios.
- **Cómo:** entrevista corta de 5 preguntas y recorrido guiado del flujo, explicado por Victor. **Al final de la reunión ella usó el prototipo por unos minutos** (fotos en el anexo H). Grabado en audio con su permiso.

| Campo | Registro |
|---|---|
| Fecha y duración | 30-nov-2026, unos 9 minutos de grabación |
| Participante | A. C., especialista de compras de **otra empresa** (no Torvesa). Usuaria representativa del ciclo pedido, asignación, cotización y seguimiento |
| Facilitan | Victor Segura (pregunta y explica) y Diego Bermeo |
| Consentimiento | Verbal al inicio y escrito: firmó el informe de la sesión; el facilitador firma con FirmaEC. El original, el audio y las fotos sin difuminar están en `05_Datos_Campo/_crudo/` |
| Límite | Valida que el flujo se entienda y sirva a quien atiende pedidos; no valida cifras de Torvesa |

| Hallazgo | Requerimientos | Lo que dijo (resumen fiel) | Resultado |
|---|---|---|---|
| H-01 | RQ-01, HU-01 | El tiempo se pierde con pedidos incompletos («piden un cuaderno y no sabes si es A4 o libreta») | Cambio: **SC-05** |
| H-02 | RQ-04, RQ-25 | En su empresa una persona asigna y un pedido no puede ir a dos ejecutivos; propone asignar solo según el centro de costos del área | Confirma RQ-04; cambio **SC-06**; conflicto **CON-09** |
| H-03 | RQ-06 | 15 minutos sería presión; en compras hay unas 48 h para atender | Conflicto **CON-10** con E7 |
| H-04 | RQ-10, RQ-12 | El borrador le serviría como cotización referencial para el comparativo; no obliga a comprar | Confirma el diseño |
| H-05 | RQ-21 | Los precios de los proveedores nunca deben salir de la empresa: rompe la ética y la competencia | Confirma el diseño |
| H-06 | RQ-09, RQ-13 | El historial por número de requerimiento u orden de compra es «indispensable»; sin él tendría que llamar al cliente y al proveedor | Confirma el diseño |

**Pendiente:** la segunda sesión con E7 (30-nov por la noche) para el informe electrónico. [FALTA-DATO: resultado]

### 6.4 Revisión de calidad del prototipo en línea (1-dic-2026)
El 1-dic revisamos el prototipo publicado (https://teamslash-torvesa.vercel.app) y su código contra esta SRS, para saber qué parte de los requerimientos ya está construida y qué falta, porque el prototipo es anterior a la mayoría de los cambios de noviembre. Se mandó un solo formulario de prueba con datos ficticios. El detalle (29 hallazgos) está en el informe de QA del equipo.

| Ya cumple | Falta o no coincide con la SRS |
|---|---|
| Consentimiento con aviso de privacidad (RQ-18), en el navegador y en el servidor | El aviso de Slack muestra el teléfono y el correo (RQ-02, SC-03 rechazada) |
| Registro de la solicitud en menos de 1 s en la prueba (RQ-01) | Si el aviso falla, se pierde (RQ-32) |
| Responsable único al tomar (RQ-04) y motivo de pérdida obligatorio (RQ-07) | La descripción es opcional y no se pide el tipo de obra (RQ-31, SC-05) |
| Registro de eventos con huellas encadenadas y su verificación (RQ-15 a RQ-17) | No hay cuentas individuales ni asignación por la gerencia (RQ-20, RQ-25 y RQ-28 a RQ-30) |
| Se ve bien en un celular de 390 px y carga en menos de 1 s | El recordatorio de los 15 min ya menciona a la gerencia y no existe el aviso de los 30 (RQ-06) |
| | Estados viejos ("Cerrado", "Archivado") en vez de los de RQ-05; "Ver ficha" lleva a una página que no existe; no se guarda el canal de origen ni el del primer contacto (RQ-01, RQ-24) |
| | La portada y el chatbot prometen "48 horas" y "precio cerrado", que no están en ningún requerimiento; el borrador con IA (RQ-11) todavía no está construido |

Lo leemos así: el prototipo cubre el flujo básico del MVP (registro, aviso, toma y registro verificable), pero los cambios que salieron de la validación todavía no están en el código. Para la entrega se declaran como **defectos conocidos** del prototipo, con su requerimiento al lado, y se corrigen en el orden de la prioridad MoSCoW. [DECIDIR-VICTOR: confirmar con Diego qué alcanza a corregir antes de la defensa]

---

## 7. Gestión de requerimientos

### 7.1 Depuración del alcance
Para que el trabajo quepa antes del **4-ene-2027**, la entrega de la asignatura se concentra en los 6 Must y en los Should del flujo de atención (registro, aviso, toma, recordatorio, estados y asignación). Lo demás se posterga o se descarta así:

| Requerimiento o pedido | Decisión | Por qué |
|---|---|---|
| Módulo de avance de obra con fotos (NEC-13) | Descartado | Es gestión de obra, no atención comercial (5 porqués, elicitación §11.4) |
| Envío automático de cotizaciones sin revisión | Descartado | La IA puede equivocarse en precios; contradice RQ-12 |
| Aplicación móvil nativa | Descartado | Costo y meses de desarrollo |
| Reasignación automática al minuto 15 (CON-06 c) | Descartado | E7 prefiere que asigne el jefe; queda como RQ-25 manual |
| Integración oficial con WhatsApp Business | Postergado | Kommo, el único con WhatsApp oficial, exige un plazo mínimo de 6 meses |
| RQ-14 Consulta sin conexión | Postergado (Won't) | El prototipo funciona con señal; cuesta 24 h |
| RQ-22 Puntaje SUS | Postergado | El cuestionario recoge datos de personas (RES-10); se propone una evaluación heurística [DECIDIR-VICTOR: DEC-21] |
| Seguimiento con recordatorios hasta el cierre (NEC-11) | Postergado | Ver SC-04 |
| Vista de carga de trabajo por asesor | Postergado | E7 la pidió; no estaba en los requerimientos y no tiene meta que la mida |
| Migración a un servidor propio (VPS) | Siguiente fase | No cambia lo que hace el sistema, sino dónde corre; ver 2.7 |
| RQ-08, RQ-10, RQ-11, RQ-12 y RQ-21 | Could: entran solo si sobra tiempo | El borrador con IA es lo más caro (30 h) y depende de un servicio externo. [DECIDIR-VICTOR: en la tesis siguen siendo obligatorios por el objetivo general] |

### 7.2 Solicitudes de cambio

Las SC-01 a SC-04 salieron de la validación con E7 del 22-nov y las SC-05 y SC-06 de la sesión con A. C. del 30-nov. Las decidió el equipo (Victor y Diego), y la gerencia de Torvesa todavía no las confirmó.

| Campo | SC-01 | SC-02 | SC-03 | SC-04 |
|---|---|---|---|---|
| Fecha | 22-nov-2026 | 22-nov-2026 | 22-nov-2026 | 22-nov-2026 |
| Pedida por | E7 | E7 | E7 | E7 |
| Qué pide | Que el jefe de equipo asigne y reasigne las solicitudes según la disponibilidad y la carga | Avisar primero al equipo y después a la gerencia | Poner el teléfono del cliente en el aviso de Slack | Recordatorios de seguimiento hasta el cierre de la venta |
| Por qué | Hoy dos asesores llaman al mismo cliente, y si alguien está en obra el cliente espera | El aviso directo a la gerencia presiona al equipo | Llamar más rápido sin abrir la ficha | Dice que atienden rápido pero fallan en el seguimiento |
| Qué toca | Nuevo RQ-25 y HU-09; RQ-04, RQ-20 y HU-08 (criterio de cuentas desactivadas); CU-13 nuevo; botones de asignación en el prototipo | RQ-06 y HU-04; el recordatorio del prototipo | RQ-02 y HU-02 | NEC-11 (sin requerimiento hoy) |
| Esfuerzo | 3 puntos (HU-09) | Sin cambio de puntos: HU-04 sigue en 2 | 0 | [FALTA-DATO: no estimado] |
| Riesgo | Medio: cambia los permisos y la regla de la toma | Bajo | Alto si se acepta: datos personales en un servicio externo (LOPDP) | Alto para el plazo: es un flujo nuevo |
| Impacto en el plazo | Entra primero en el sprint 3 | Ninguno | Ninguno | No cabe antes del 4-ene-2027 |
| Decisión | **Aprobada** | **Aprobada** (los 30 min son propuesta del equipo) | **Rechazada**: el teléfono queda en la ficha, a un clic | **Postergada** |
| Estado | Incorporada en la SRS v0.1 | Incorporada en la SRS v0.1 | Cerrada | Anotada para después |

| Campo | SC-05 | SC-06 |
|---|---|---|
| Fecha | 30-nov-2026 | 30-nov-2026 |
| Pedida por | A. C. | A. C. |
| Qué pide | Que el formulario pida los detalles mínimos del pedido antes de enviarlo | Asignación automática según el centro de costos de cada área |
| Por qué | Los pedidos incompletos son donde más tiempo se pierde | Evitar que alguien asigne a mano |
| Qué toca | RQ-01 (nuevo criterio), HU-01, pantalla V-01 y formulario P-02 | RQ-25, HU-09, V-03 y CU-13 |
| Esfuerzo | 1 punto | 5 puntos |
| Riesgo | Bajo: un formulario más largo puede espantar al cliente, por eso solo tipo de obra y descripción | Medio: contradice SC-01 (E7) |
| Impacto en el plazo | Ninguno | No cabe antes del 4-ene-2027 |
| Decisión | **Aceptada**: el formulario no se envía sin tipo de obra y una descripción del proyecto | **Aplazada** (ver CON-09) |
| Estado | Incorporada en la v0.2 como RQ-31; falta en el prototipo | Anotada para después |

Cambios menores de la validación con E7, que se aprobaron sin solicitud aparte porque no cambian el alcance:
- RQ-01: el mensaje de «lo contactaremos en 15 minutos» y el canal de origen;
- RQ-09: la ficha agrega paquetes de interés, objeciones y próximo seguimiento;
- RQ-24: la definición de «atendido».

---

## 8. Anexos: evidencias de elicitación

Las evidencias van solo con iniciales. Los originales con nombres y firmas están en `05_Datos_Campo/_crudo/` y no se publican.

| # | Técnica | Planificación | Evidencia | Hallazgos |
|---|---|---|---|---|
| A | **Entrevista estructurada en censo** (iteración 1) | Mayo de 2026; 8 preguntas (P1 a P8) a las 5 personas clave de la gerencia y la operación de Torvesa; facilitan Victor y Diego | Informe Final de TEAMSLASH, pp. 9-10, Tabla 1 y Anexo C. [FALTA-DATO: fecha exacta] | 40 % revisa mensajes cada 3-4 h y 20 % solo en casa; 4 de 5 reciben clientes en su WhatsApp personal; 4 de 5 ponen 15 min como límite; 3 de 5 quieren los motivos de pérdida cada semana; 4 de 5 piden un módulo de avance de obra (descartado) |
| B | **Prototipo funcional (MVP)** | Sprint 3 del proyecto integrador (julio de 2026); 10 envíos simulados en red móvil 4G de obra | Informe Final, pp. 23-24, Tabla 3 | Aviso en 3,2 s en promedio; primer contacto de 4 a 11 min en los simulacros; 100 % de envíos registrados; se agregó el botón «Ver ficha» |
| C | **Cuestionario Kano** | Google Forms del 22-nov-2026 con las 10 funciones del Deber 1, importancia de 1 a 5 y preguntas abiertas; 7 personas de fuera de Torvesa | Hoja de respuestas y tablas del Deber 1 (anexo), solo con iniciales | 6 de 10 indiferentes; registro y toma de rendimiento; recordatorio de deleite (0,71); borrador con IA básico (−0,57). Limitaciones: solo E7 es del público objetivo y E5, E6 y E7 respondieron en serie |
| D | **Entrevista semiestructurada y recorrido guiado** | 22-nov-2026, por Teams, 35 min; 12 preguntas abiertas y 16 frases de las historias; guion y acta preparados antes | Cuestionario y acta firmados por E7 con FirmaEC; captura de Teams con el nombre difuminado | Ver 6.2 y las SC-01 a SC-04 |
| E | **Análisis de documentos y literatura** | 11 al 25-oct-2026; Victor | Matriz de afirmaciones v0.4 y fichas de fuentes | La LOPDP exige consentimiento, minimización y plazos de conservación; ningún plazo exacto de respuesta está respaldado por la literatura, así que los 15 min son una meta de diseño |
| F | **Análisis de herramientas competidoras** | 19 al 25-oct-2026; Diego | Inventario de herramientas v0.2 | Solo Kommo integra WhatsApp oficial (plazo mínimo de 6 meses); HubSpot y Zoho tienen planes gratis para 2-3 usuarios; Obsidian es gratis para uso comercial |
| G | **Modelado del proceso actual (BPMN)** | 25-oct-2026; Diego | `2026-10-25_AS-IS_v0.1.png` | Cinco puntos críticos (ver 5.2) |
| H | **Entrevista corta y recorrido guiado del prototipo** | 30-nov-2026, unos 9 min; 5 preguntas y el flujo de las pantallas V-01 a V-09; guion preparado antes | Informe de la sesión firmado por A. C. (copia con el nombre tapado) y 4 fotos con las caras difuminadas, en `07_Flujos_Diseno/evidencias_IR/`; audio y transcripción en `_crudo/` | Ver 6.3, SC-05, SC-06, CON-09 y CON-10 |

**Cumplimiento del requisito de elicitación:** se aplicaron más de tres técnicas distintas. Con partes interesadas reales: el censo (personal de Torvesa), el cuestionario Kano, la entrevista con E7 y la sesión con A. C. (usuarios representativos de otras empresas). Las demás son técnicas sin personas.
