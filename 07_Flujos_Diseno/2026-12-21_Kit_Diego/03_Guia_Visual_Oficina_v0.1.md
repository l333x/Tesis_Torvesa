---
titulo: "Guía visual obligatoria de la oficina de agentes y de TEAMSLASH"
version: v0.1
fecha: 2026-12-21
para: "Diego y su IA (Claude Code u otra). Se aplica al panel `panel/` y a cualquier pantalla nueva"
autor_borrador: "Claude, a pedido de Victor"
base: "C:\\Users\\vasha\\.claude\\skills\\diseno-paginas\\DESIGN.md (sistema de diseño único de la tesis) · capturas del 10-dic · flujos v0.2"
estado: "OBLIGATORIA desde su entrega. Solo Victor la cambia (nueva versión, nunca se edita encima)"
tags: [diseno, oficina, agentes, guia-visual, kit-diego]
---

# Guía visual de la oficina v0.1

**Para la IA de Diego, antes de tocar una sola línea de interfaz:** esta guía manda sobre tu criterio estético. No propongas otra paleta, otra tipografía ni otro tema. Si un caso no está cubierto, aplica la razón de la regla más cercana y anótalo en el commit como `[GUIA-HUECO]` para que Victor lo decida. Antes de cada commit de interfaz, pasa la lista de la §11 y pega el resultado en el mensaje del commit.

**Por qué existe:** las capturas del 10-dic muestran un panel oscuro, con acento violeta, etiquetas en mayúsculas espaciadas («ACTIVIDAD», «AHORA», «HABLA CON BRUNO») y un color distinto por personaje (rosado, violeta, verde, naranja). Funciona, pero no se parece al resto de la tesis (documento, diapositivas, Excel, figuras) y el tribunal verá dos productos. Desde hoy hay un solo sistema visual: el de `DESIGN.md`.

## 1. Lo que cambia respecto del panel del 10-dic

| Hoy (capturas del 10-dic) | Desde esta guía |
|---|---|
| Tema oscuro casi negro | **Tema claro sobre papel** (#F5F1E8). Un solo tema; no hay modo oscuro en esta versión |
| Acento violeta (#B9A5F5 aprox.) en botones y foco | **Cobre** como único acento (§2) |
| Un color por personaje (10 colores) | **Un color por zona** (§3). El personaje toma el color de su zona |
| Rojo y verde de estado solo como punto de color | Estado con **color + ícono + texto** siempre (§4) |
| Etiquetas «ACTIVIDAD», «AHORA», «CIFRAS» en mayúsculas espaciadas | Mayúscula solo al inicio: «Actividad», «Ahora», «Cifras» |
| Títulos de zona en el piso en mayúsculas («COTIZACIONES») | Nombre de zona en la placa de la zona, en tinta, mayúscula inicial |
| Fuente serif cursiva en el subtítulo | Archivo para títulos, Source Sans 3 para texto, sin cursiva (§5) |
| Pastillas rosadas «te necesita» | Chip de estado de la §4 |

La lógica, los permisos y los nombres de los agentes **no** cambian con esta guía. Es solo la capa visual.

## 2. Tokens de color

Úsalos como variables CSS en un único archivo (`panel/static/tokens.css` o el equivalente que ya exista). **Prohibido escribir un hex suelto en otro archivo.**

```css
:root {
  /* Superficies */
  --papel:      #F5F1E8;  /* fondo de toda la página */
  --tarjeta:    #FFFFFF;  /* tarjetas, chat, modales */
  --arena:      #E8DDC8;  /* encabezados de tabla, superficie elevada, chip "en espera" */
  --linea:      #D6CBB5;  /* bordes y separadores de 1 px */

  /* Texto (tres roles, nada más) */
  --tinta:      #1B2430;  /* texto principal          13,9:1 sobre papel */
  --tinta-2:    #3A4452;  /* texto secundario          8,8:1 */
  --apagado:    #5E6470;  /* metadatos, horas, notas   5,3:1  (ver nota) */

  /* Acento único */
  --cobre:        #B5652B; /* anillo de selección, borde activo, subrayado, cifra clave grande */
  --cobre-oscuro: #9A5322; /* relleno del botón primario y cobre usado como texto  5,8:1 con blanco */

  /* Semánticos (solo con significado) */
  --ladrillo:     #9C3D27; /* te necesita, error, riesgo       6,0:1 */
  --ladrillo-suave:#F7E4DE;
  --salvia:       #4E7A5A; /* trabajando, correcto (rellenos e íconos) */
  --salvia-texto: #3F6A4B; /* salvia usada como texto           5,5:1 */
  --salvia-suave: #E3EDE5;
  --dorado:       #E3A35F; /* en espera (solo relleno o punto, nunca texto sobre claro) */
  --dorado-suave: #F7E7CF;
  --azul:         #3F6585; /* segunda serie en gráficos y zona Cotizaciones */
}
```

**Notas obligatorias:**
- `--apagado` es #5E6470 y no el #6B7280 de `DESIGN.md`, porque el de `DESIGN.md` da 4,3:1 sobre papel y aquí la regla es ≥ 4,5:1. Es la misma familia, un paso más oscuro.
- `--cobre-oscuro` no es un segundo acento: es el mismo cobre con contraste suficiente para llevar texto blanco (el cobre base con blanco da 4,3:1 y no pasa).
- El dorado sobre fondo claro da 1,9:1. **Nunca** se escribe texto en dorado sobre papel o blanco. Solo va como relleno de un punto o de un chip con texto en tinta.
- **Cobre aparece como máximo en 2 lugares por pantalla**: el botón primario y el elemento seleccionado (agente o zona activa). Si aparece en un tercer sitio, sobra.

## 3. Un color de zona por área

El color de zona identifica **dónde** trabaja un agente; no dice si algo está bien o mal. Se eligieron tonos de material de obra (arcilla, pizarra, nogal…), todos de valor medio o bajo y poco saturados, para que **ninguno compita con el cobre** ni se confunda con ladrillo, salvia o dorado de estado.

| Zona | Agentes | Marcador | Piso (tinte) | Ícono de línea | Razón del tono |
|---|---|---|---|---|---|
| Recepción | Rita | arcilla `#8C6A43` | `#F0E6D6` | puerta | Entrada de la obra, tierra |
| Cotizaciones | Bruno e Iván | azul `#3F6585` | `#E1E8EF` | regla y plano | Planos, la zona de trabajo técnico |
| Historial | Hugo | pizarra `#55606E` | `#E5E7EA` | carpeta | Archivo, papel viejo |
| Seguimiento | Sara | ciruela `#6D4C63` | `#EDE4EA` | reloj | Distinta de todo estado; marca tiempo |
| Datos | Celia | tinta `#1B2430` | `#E2E4E8` | candado | Custodia: lo más serio va en el tono más serio |
| Coordinación | Lía | petróleo `#2F6468` | `#DDE9E8` | flechas que se reparten | Reparte trabajo entre zonas |
| Avisos | Tomás | musgo `#5E6B3B` | `#E9EAD9` | campana | Slack; el canal de avisos |
| Gerencia | Persona de gerencia | nogal `#4A3B2E` | `#E6DED4` | sello de aprobación | El escritorio de quien firma |

**Cómo se usa el color de zona (y cómo no):**
- **Sí:** el piso de la zona en el dibujo isométrico (tinte), un borde superior de 4 px en la tarjeta del agente, el anillo de 2 px del avatar y el ícono de la zona.
- **No:** en botones, en texto de cuerpo, en fondos de chat ni en estados. El nombre de la zona y del agente va siempre en `--tinta`.
- **El asesor** (persona) usa el tinte de Recepción en su escritorio del dibujo: trabaja con lo que entra.
- Todos los marcadores dan ≥ 3:1 contra papel (contraste de objetos gráficos, WCAG 1.4.11). Ninguno se usa como texto.
- Si se agrega una zona nueva (por ejemplo Reportes con Marco), **Victor elige el tono**; la IA no inventa uno.
- Los agentes de ampliación (Facturas, Órdenes) se dibujan en gris `--linea` con el chip «Próximamente» de la §4.

## 4. Estados semánticos

Un estado **nunca** se comunica solo con color. Siempre van juntos punto de color + ícono + palabra.

| Estado | Cuándo | Chip (fondo / borde / texto) | Ícono (16 px, trazo 1,8) | Texto exacto |
|---|---|---|---|---|
| Te necesita | Hay algo que espera a una persona (borrador sin aprobar, solicitud sin primer contacto) | `--ladrillo-suave` / `--ladrillo` / `--ladrillo` | círculo con signo de exclamación | «Te necesita» + cuántos: «Te necesita · 2» |
| Trabajando | El agente está ejecutando una tarea ahora | `--salvia-suave` / `--salvia` / `--salvia-texto` | engranaje (estático, sin girar) | «Trabajando» |
| En espera | Libre, sin pedidos | `--arena` / `--linea` / `--tinta-2`, punto `--dorado` | media luna o reloj de arena | «En espera» |
| Próximamente | Función o agente que aún no existe | transparente / borde discontinuo `--linea` / `--apagado` | ninguno | «Próximamente» |
| Error | Falló la IA o la conexión | `--ladrillo-suave` / `--ladrillo` / `--ladrillo` | triángulo | Qué falló y qué hacer: «No respondió la IA. Prueba de nuevo en un minuto» |

- Sin animaciones en bucle: «Trabajando» no gira ni parpadea. Si hace falta mostrar progreso, el texto cambia («Trabajando · 8 s»).
- El conteo de «Por aprobar» en la barra superior usa el mismo chip de «Te necesita» cuando es mayor que cero, y el de «En espera» cuando es cero.

## 5. Tipografía

| Uso | Familia y peso | Tamaño / interlineado |
|---|---|---|
| Nombre del producto en la barra («TEAMSLASH · Oficina de agentes») | Archivo 600 | 18 / 24. «TEAMSLASH» es nombre propio, por eso va en mayúsculas; nada más lo hace |
| Título de pantalla o de modal | Archivo 600 | 24 / 32 |
| Nombre del agente en la tarjeta | Archivo 600 | 20 / 28 |
| Cuerpo, chat, tabla | Source Sans 3, 400 (600 para resaltar) | 15 / 22 |
| Etiquetas y encabezados de bloque («Ahora», «Habla con Bruno») | Source Sans 3, 600 | 13 / 20, mayúscula inicial, sin espaciado extra |
| Metadatos (hora, «hace 3 min») | Source Sans 3, 400, `--apagado` | 13 / 20 |
| Códigos (SOL-0009, CLI-0003, COT-0003-v2) | `ui-monospace, Consolas, monospace`, 500 | 14 / 20, `font-variant-numeric: tabular-nums` |
| Cifras de tarjeta | Archivo 500, `tabular-nums` | 28 / 32 |

- Carga de fuentes: Google Fonts (`Archivo:wght@500;600` y `Source+Sans+3:wght@400;600`) con `font-display: swap`, y de respaldo `system-ui, "Segoe UI", sans-serif`.
- Sin cursiva para enfatizar. Sin pesos 800 o 900. Sin texto en degradado.
- Fechas y cifras con formato de Ecuador: «10 dic 10:17», «11 s», «1.250», «9,5».

## 6. Espaciado, radios y profundidad

- **Solo múltiplos de 4 px**: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64.
  - Dentro de un control: 8 a 12. Entre filas de una lista: 8. Entre grupos: 16 a 24. Entre secciones: 32 a 48.
  - Relleno de tarjeta: 20. Relleno de página: 24 en escritorio, 16 en celular.
- **Radios:** chip 6, botón y campo 8, tarjeta 12, modal 16. Nada en forma de píldora salvo los chips.
- **Profundidad:** pasos de superficie (papel → blanco → arena) y bordes de 1 px `--linea`. Sombra máxima `0 1px 2px rgba(0,0,0,.05)`; los modales pueden usar `0 8px 24px rgba(0,0,0,.06)`. Sin vidrio, sin brillos, sin sombras de color.
- **Movimiento:** solo color, opacidad y transform; curva `cubic-bezier(0.22, 1, 0.36, 1)`; 150 ms al pasar el mouse, 200 ms en menús, 300 ms al abrir la tarjeta. Respeta `prefers-reduced-motion: reduce` (sin transiciones).

## 7. Componentes

### 7.1 Tarjeta de agente (panel lateral)
Orden fijo, de arriba abajo:
1. Borde superior de 4 px con el color de zona.
2. Avatar 40 px con anillo de zona, **nombre** (Archivo 600, 20) y debajo su trabajo en una línea («Borradores de cotización»).
3. Chip de estado (§4) a la derecha del nombre.
4. «Ahora»: una línea con lo último («Último borrador: 10 dic 10:17»).
5. «Qué le puedes pedir»: 2 o 3 preguntas sugeridas como botones secundarios.
6. Chat (§7.3).
7. «Cifras» (máximo 3, con su referencia: «11 s vs. 22 s del 7-dic»).
8. «Por dentro» cerrado por defecto (programa, modelo, requisitos RQ). Es para el tribunal y para Diego, no para la gerencia.

Ancho 400 px en escritorio; en celular ocupa la pantalla completa con botón «Volver a la oficina» arriba.

### 7.2 Botones
| Tipo | Fondo | Texto | Borde | Uso |
|---|---|---|---|---|
| Primario | `--cobre-oscuro` | blanco, 600 | ninguno | **Una sola** acción principal por vista: «Aprobar», «Entrar», «Enviar» |
| Secundario | `--tarjeta` | `--tinta` | 1 px `--linea` | «Revisar», «Cerrar», «Ir con Bruno», preguntas sugeridas |
| Peligro | `--tarjeta` | `--ladrillo` | 1 px `--ladrillo` | «Devolver» (cuando exista), «Dar de baja» |
| Deshabilitado | `--arena` | `--apagado` | ninguno | Con un texto que diga por qué: «Solo la gerencia aprueba» |

- Alto mínimo 44 px, relleno horizontal 16, radio 8. Texto sin punto final y en infinitivo o imperativo corto.
- Al pasar el mouse: el primario oscurece un 8 %; el secundario toma fondo `--papel`.

### 7.3 Chat con un agente
- Mensaje de la persona: a la derecha, fondo `--arena`, texto `--tinta`, radio 12.
- Respuesta del agente: a la izquierda, fondo `--tarjeta`, borde 1 px `--linea`, con una franja izquierda de 3 px del color de zona del agente que responde (así se ve cuando Lía reparte y contestan Rita y Sara).
- Rechazos y derivaciones («Eso lo hace Bruno», «No doy teléfonos…»): misma burbuja con el ícono de escudo y el botón secundario «Ir con …». No se pintan de rojo: rechazar es lo correcto.
- Campo de texto: alto 44, borde `--linea`, foco con anillo cobre; texto de ayuda «Escribe a Hugo» sin puntos suspensivos.
- Las rutas internas de la bóveda (`04_Cotizaciones/COT-0003-v2.md`) **no se muestran a la gerencia**; se muestra «Ver el borrador completo» (botón secundario).

### 7.4 Chip de estado
Alto 24, relleno 4 × 8, radio 6, ícono 14 px + texto 13/600. Ver tabla de la §4.

### 7.5 Tabla de actividad
- Columnas: Hora · Quién · Qué hizo · Código. Hora en `--apagado` y `tabular-nums`.
- Filas de 40 px, separador de 1 px `--linea`, encabezado con fondo `--arena`.
- «Quién» lleva el punto de color de la zona (8 px) antes del nombre.
- Muestra las 20 últimas, con «Ver más» abajo. Sin barras de desplazamiento dentro de otra barra de desplazamiento (en la captura 02 hay dos).
- Nunca muestra el texto del pedido ni datos de contacto (ya es así; se mantiene).

### 7.6 Barra superior
Izquierda: «TEAMSLASH · Oficina de agentes». Centro: tres contadores como texto con cifra (Abiertas 6 · Nuevas 2 · Por aprobar 2, este último con chip «Te necesita» si es > 0). Derecha: cuenta y rol («Gerencia») y botón secundario «Salir». La franja «Datos del prototipo…» pasa a una línea de 13 px en `--apagado` debajo de la barra.

### 7.7 Dibujo isométrico
- Fondo del lienzo `--papel`; paredes `--arena`; muebles en `--linea` y `--tinta-2`; pisos con el tinte de su zona.
- Placa de zona: rectángulo blanco con borde de zona, nombre en tinta 13/600. Se acaban los rótulos en mayúsculas sobre el piso.
- Personajes: ropa del color de marcador de su zona; piel y pelo variados y neutros. Sin colores neón.
- Ventanas sin estrellas ni cielo nocturno (el tema es de día).

## 8. Accesibilidad (se comprueba, no se supone)

1. Contraste de texto ≥ 4,5:1 (≥ 3:1 en texto de 24 px o más, o 19 px en 600). Objetos gráficos y bordes que informan ≥ 3:1. Los pares de esta guía ya están medidos.
2. Foco visible en todo lo que se puede pulsar: `outline: 2px solid var(--cobre); outline-offset: 2px;`. Nunca `outline: none` sin reemplazo.
3. Objetivo táctil ≥ 44 × 44 px, incluidos los personajes del dibujo (zona pulsable invisible si el dibujo es más chico).
4. Todo se usa con teclado: Tab recorre la barra, la lista del equipo de abajo y la tarjeta; Enter abre; Esc cierra modales.
5. Cada personaje SVG lleva `role="button"` y `aria-label="Bruno, Cotizaciones, te necesita"`.
6. Los chips de estado tienen el texto en el DOM (no solo `title`).
7. Probado a 1440, 768 y 390 px, sin desplazamiento horizontal.

## 9. Prohibido

- Degradados de cualquier tipo, texto con degradado, brillos, sombras de color, efecto vidrio.
- Violeta, rosado o neón en cualquier parte.
- Emojis como íconos o como estado (✨ 🤖 ⚠️ ✅ 🔴). Los íconos son SVG de línea, 16 o 18 px, trazo 1,8, color del texto.
- Etiquetas en mayúsculas espaciadas. Mayúsculas solo en siglas y en «TEAMSLASH».
- Signos de exclamación, «Bienvenido 👋», puntos finales en botones y títulos.
- Animaciones en bucle (giros, latidos, puntos que saltan).
- Un hex fuera de `tokens.css`. Un tercer uso del cobre en la misma vista.
- Mostrar a la gerencia rutas de archivos, nombres de modelos o códigos de requisito fuera de «Por dentro».
- Las palabras «piloto» e «implementado» en cualquier texto de pantalla.
- Datos reales de personas. Todo dato de ejemplo es ficticio y se nota que lo es.

## 10. Slack (lo que sí se puede controlar)

Slack impone su propio estilo; no se pelea con él. Lo que sí se controla:
- **Tarjeta de solicitud nueva:** primera línea «Solicitud nueva · SOL-0012 · Remodelación», segunda «Llegó a las 10:05. Primer contacto antes de las 10:20». Un solo botón primario «Tomar» (estilo `primary` de Slack). Sin emojis de adorno.
- **Recordatorio de 15 min:** empieza con «Sin primer contacto:» y el código. Sin «⚠️».
- **Respuestas del bot de la Bóveda:** mismas frases que la oficina («Eso lo hace…», «No doy teléfonos…»), para que el asesor y la gerencia lean el mismo sistema.
- Icono de las apps de Slack: cuadrado tinta con «/» en cobre. Nombre: «TEAMSLASH» y «TEAMSLASH Bóveda».

## 11. Lista de verificación antes de cada commit de interfaz (12 puntos)

La IA de Diego la recorre y pega en el commit: `Guía visual v0.1: 12/12` o los puntos que fallan con su motivo. **Si falla uno, no hay commit de interfaz.**

1. [ ] Ningún hex fuera de `tokens.css` (`grep -rnE "#[0-9A-Fa-f]{6}"` en los archivos de interfaz solo encuentra `tokens.css` y los SVG de íconos con `currentColor`).
2. [ ] Fondo de página `--papel`; tarjetas blancas; sin tema oscuro.
3. [ ] Cobre en 2 lugares o menos por vista (botón primario y selección).
4. [ ] Cada agente usa el color de **su zona** de la §3, y solo en piso, borde superior, anillo e ícono.
5. [ ] Todo estado tiene color + ícono + palabra (te necesita, trabajando, en espera, próximamente, error).
6. [ ] Ninguna etiqueta en mayúsculas espaciadas; ningún emoji; ningún signo de exclamación.
7. [ ] Títulos en Archivo, texto en Source Sans 3, códigos en monoespaciada con `tabular-nums`.
8. [ ] Todo espacio, relleno y margen es múltiplo de 4.
9. [ ] Contraste ≥ 4,5:1 en texto (comprobado con la herramienta de contraste del navegador en al menos los botones, los chips y la tabla).
10. [ ] Foco visible con Tab en todo lo pulsable y objetivos de 44 px o más.
11. [ ] Revisado a 1440, 768 y 390 px sin desplazamiento horizontal; captura nueva guardada si cambió algo visible.
12. [ ] Ningún texto en pantalla dice «piloto» ni «implementado», y no se muestran rutas ni datos de contacto a la gerencia.

## 12. La landing de Torvesa (después, no ahora)

La página del formulario (`teamslash-torvesa.vercel.app`) se rehará más adelante **con esta misma guía**: papel, tinta, cobre como único acento, Archivo y Source Sans 3, y el mensaje «lo contactamos en 15 minutos» como cifra clave. **No se toca esta semana**; la prioridad es la oficina y las pruebas. Cuando Victor lo pida, se abre una v0.2 de esta guía con la sección de la landing.

---
*Pendiente de esta versión:* las capturas del manual de uso (`Manual_Uso_Oficina_y_Slack_v0.1.pdf`) son del 10-dic, anteriores a esta guía. Cuando Diego aplique la guía, se reemplazan por capturas nuevas con los mismos nombres de archivo y número.
