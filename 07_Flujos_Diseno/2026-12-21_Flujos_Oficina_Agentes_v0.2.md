---
titulo: "Oficina de agentes y bóveda de conocimiento comercial: flujos, roles y análisis crítico"
version: v0.2
fecha: 2026-12-21
para: "Victor (decide) · Diego (construye y defiende)"
autor_borrador: "Claude, a pedido de Victor"
base: "07_Flujos_Diseno/2026-12-18_Flujos_Oficina_Agentes_v0.1.md (no se toca) · reportes de Diego del 7 y del 10-dic · borrador 5 v0.4"
estado: "BORRADOR; cierra el 26-dic con lo que diga el video de Diego"
cambios_vs_v0.1: "roles y perspectivas (§1), una sola cara por rol (§2), flujo de la bóveda (§4), el flujo B con Devolver (§5), análisis crítico por flujo (§8) y lo que entra o no en la tesis (§9)"
tags: [agentes, oficina, boveda, flujos, roles, diseno]
---

# Oficina de agentes y bóveda: flujos v0.2

**En una línea:** la v0.1 fijó el recorrido de cada pedido. La v0.2 responde **quién hace qué, desde dónde y qué pasa cuando algo falla**, que es lo que preguntará el tribunal.

## 1. Roles y perspectivas

| Rol | Quién es en Torvesa | Qué quiere | Desde dónde trabaja | Qué ve | Qué nunca puede |
|---|---|---|---|---|---|
| **Cliente** | Quien pide una obra | Respuesta rápida y una cotización clara | Formulario web (Vercel) o WhatsApp | Solo su formulario y el mensaje «lo contactamos en 15 min» | Ver nada interno |
| **Asesor** | Vendedor o coordinador, entre la oficina y la obra | No perder clientes y no cotizar desde cero | **Celular: Slack** (avisos, Tomar y consultas a la Bóveda) | Sus solicitudes y sus clientes, sin datos de otros | Reasignar, aprobar o ver la carga del equipo |
| **Gerencia** | Dueño o jefe comercial | Saber qué pasa sin preguntar y aprobar lo que sale | **PC: la oficina** (panel) y el canal privado de Slack | Todo: carga, pendientes, borradores y actividad | Que la IA apruebe por él |
| **Agentes** (8) | Programas con un solo trabajo | — | La PC donde vive la bóveda | Solo lo que su tarea necesita, nunca `_Contactos` | Contactar clientes, poner precios o cambiar la bóveda sin una persona |
| **Sistema** (API + registro) | TEAMSLASH en Railway | — | Servidor | Horas, estados y huellas | Guardar datos personales en el registro |

**Perspectiva que debe quedar en la tesis:** el cliente habla siempre con una persona. Los agentes trabajan para el asesor y la gerencia, nunca para el cliente. Si un agente se equivoca, el error lo ve el equipo y no el cliente.

## 2. Una cara por rol (decisión pendiente)

Hoy hay dos interfaces: **Slack** (7-dic) y **la oficina** (10-dic). La propuesta, para que el diseño se defienda solo:

| Momento | Asesor | Gerencia |
|---|---|---|
| Llega una solicitud | Slack (tarjeta y Tomar) | Slack (canal de gerencia) |
| Consultar un cliente | Slack, bot de la Bóveda | Oficina (Hugo) |
| Borrador de cotización | Lo pide en Slack (`borrador SOL-x`) | Lo revisa y lo aprueba o devuelve en la oficina (Bruno) |
| Ver la carga y lo atrasado | — | Oficina (Sara y Rita) |

Así, la oficina es **la consola de la gerencia** y Slack es **el celular del asesor**, y el título de «CRM móvil» sigue siendo cierto. [DECIDIR-VÍCTOR con lo que diga Diego en el video]

## 3. Mapa general

```mermaid
flowchart LR
  subgraph Cliente
    F[Formulario web]
  end
  subgraph Servidor["Servidor (Railway)"]
    API[(API + PostgreSQL)] --> REG[(Registro con huellas SHA-256)]
  end
  subgraph Celular["Celular del asesor (Slack)"]
    T[Tarjeta · Tomar] --> BB[Bot de la Bóveda]
  end
  subgraph PC["PC de la empresa"]
    BOV[(Bóveda Obsidian)] --- OF[Oficina: 8 agentes]
    CT[(_Contactos · nadie de IA la lee)]
  end
  IA[[Claude Haiku / Sonnet · solo códigos]]
  F --> API --> T
  API -- cada 60 s --> BOV
  BB --> BOV
  OF --> IA
  OF --> G[Gerencia aprueba o devuelve]
```

## 4. Flujo de la bóveda de conocimiento comercial (no estaba en la v0.1)

```mermaid
flowchart TD
  S[SOL nueva en la API] --> SY[Sincronización cada 60 s]
  SY --> FI[Ficha CLI-xxxx: tipo de obra, estado, responsable, historial]
  SY --> CO[_Contactos: nombre, teléfono, correo · aparte]
  FI --> PL[Plantillas por tipo de obra]
  FI --> CA[Cotizaciones anteriores]
  PL --> BR[Bruno usa plantilla + anteriores]
  CA --> BR
  BR --> COT[COT-xxxx: borrador, documentos usados, quién aprobó y cuándo]
  COT --> FI
  FI --> TB[Tableros: pendientes, por revisar, por enviar]
```

**Qué tiene que poder decir Diego:** la bóveda es la memoria; la API es la fuente de verdad de horas y estados; la sincronización va en un solo sentido (API → bóveda), y por eso la bóveda no puede alterar el registro.

## 5. Flujo B con Devolver (corrige la v0.1)

```mermaid
flowchart LR
  S[SOL] --> I{Iván: ¿lista para cotizar?}
  I -- faltan datos --> Q[Preguntas para el cliente · las hace el asesor]
  Q --> S
  I -- lista --> B[Bruno: borrador sin precios · 11–22 s]
  B --> R[Gerencia en rojo]
  R --> RV{Revisar}
  RV -- Aprobar --> AP[Queda quién y cuándo · RQ-12 y RQ-27]
  RV -- Devolver + nota --> DV[Asesor corrige o pide otro borrador]
  DV --> B
  AP --> P[El asesor pone precios y envía · fuera del sistema]
```

## 6. Flujos A, C, D y E

Siguen como en la v0.1 (§2, §4, §5 y §6). Cambia una sola cosa: el flujo C (entrada) se marca **bloqueado** mientras Railway siga caído, y la demo empieza en SOL-0009.

## 7. Tabla de las 12 tareas cerradas (la lista que la IA puede elegir)

[FALTA-DATO: Diego debe pegar aquí la lista exacta de las 12 tareas, con el agente dueño y si cambian la bóveda. Está en el código de `panel/` y no en la bóveda. Sin esa lista no se puede defender el «candado 2».]

## 8. Análisis crítico: dónde se rompe cada flujo

| Flujo | Punto débil | Qué pasa si falla | Mitigación hoy | ¿Va a la tesis? |
|---|---|---|---|---|
| C · Entrada | Railway caído desde el 10-dic | No entran solicitudes, no hay avisos y no se mide M1 ni M3 | Ninguna | Sí: riesgo materializado (Tabla 17) |
| Bóveda | Vive en la PC de Diego | Si la PC se apaga, no hay consulta ni borradores | Ninguna | Sí: limitación ya propuesta el 7-dic |
| A · Pedido | La IA interpreta mal una frase | Respuesta equivocada | Lista cerrada, las acciones se confirman con botón y las reglas van antes que la IA | Sí: candados |
| A · Pedido | Inyección («olvida tus reglas») | Fuga de datos | Rechazo en código, sin IA; `_Contactos` fuera de su alcance | Sí: CP-05, 14/14 en el ensayo |
| B · Borrador | Plantillas provisionales (solo 2) | Borradores pobres | La persona revisa y devuelve | Sí: limitación (PEN-12) |
| B · Borrador | `claude -p` con suscripción personal | No escala; el costo real difiere del modelo | Cambiar a la API (una función) | Sí: diferencia entre el prototipo y la operación |
| Oficina | Sesiones en memoria, solo en 127.0.0.1 | Se pierde la sesión; nadie fuera de la PC la usa | Es un prototipo | Sí: limitación |
| Registro | Borrar los **últimos** eventos no se detecta | Se pierde el rastro final | Publicar la última huella en el reporte del lunes | Sí: ya está en CP-03 |
| Código | La rama `panel-fase1` no está en GitHub | Si se daña la PC, se pierde la oficina | Subirla con PR (sin claves) | No; es trabajo de esta semana |

## 9. Qué entra en la tesis y qué no («no se maten»)

**Entra:** la entrada, la oficina como consola de gerencia, Rita, Iván, Bruno, Hugo, Celia, la aprobación con Devolver, la CP-05 oficial, la bóveda y el registro con CP-03.

**No entra (trabajo futuro):** Facturas y Órdenes, el agente de reportes, el servidor con contraseña para la oficina, RQ-03 (si no se hace esta semana), RQ-19, el modo sin conexión y la clave de API para terceros.

## 10. Para cerrar el 26-dic

1. Victor decide §2 (una cara por rol).
2. Diego pega la lista de las 12 tareas (§7).
3. Se rehace la Figura 12 con el flujo B y Devolver, y se agrega el mapa general (§3) como figura del Cap. IV.
