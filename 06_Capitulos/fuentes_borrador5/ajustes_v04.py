# Borrador 5 v0.4 (18-dic): oficina de agentes con los nombres de Diego, flujo (Figura 12),
# candados, RQ-33 a RQ-37 propuestos, prueba CP-05 y dos coherencias. Parte del v0.3, que no se toca.
# Uso: ajustes_v04.py entrada_v03.docx figura.png salida_v04.docx ; luego exportar_borrador5.ps1 salida_v04.docx
import docx, re, copy, sys
from docx.shared import Cm
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

d = docx.Document(sys.argv[1]); FIG = sys.argv[2]; SAL = sys.argv[3]
body = d.element.body
T_ = lambda e: ''.join(x.text or '' for x in e.iter(qn('w:t')))
def ps():
    return [e for e in body if e.tag == qn('w:p') and not Paragraph(e, d).style.name.lower().startswith('toc')]
def f(ini):
    L = [e for e in ps() if T_(e).startswith(ini)]
    assert len(L) == 1, ('no está o repetido', ini, len(L))
    return L[0]
def limpio(e):
    for x in list(e):
        if x.tag != qn('w:pPr'): e.remove(x)
def runs(e, txt):
    p = Paragraph(e, d)
    for t in re.split(r'(\*\*.+?\*\*|\*.+?\*)', txt):
        if not t: continue
        b = t.startswith('**'); i = not b and t.startswith('*')
        r = p.add_run(t.strip('*') if b or i else t); r.bold = b or None; r.italic = i or None
def sub(ini, a, b):
    e = f(ini); t = T_(e); assert a in t, (ini, a)
    ts = list(e.iter(qn('w:t')))
    for x in ts:
        if a in (x.text or ''):
            x.text = x.text.replace(a, b); x.set(qn('xml:space'), 'preserve'); return
    k = t.index(a); pos = 0; h = False
    for x in ts:
        s = pos; L = len(x.text or ''); pos += L
        if pos <= k or s >= k + len(a): continue
        i = max(0, k - s); j = min(L, k + len(a) - s)
        x.text = x.text[:i] + ('' if h else b) + x.text[j:]; x.set(qn('xml:space'), 'preserve'); h = True
def como(modelo, txt):
    sz = next((r.font.size for r in Paragraph(modelo, d).runs if r.font.size), None)
    e = copy.deepcopy(modelo); limpio(e); runs(e, txt)
    if sz:
        for r in Paragraph(e, d).runs: r.font.size = sz
    return e
def sig(e, *els):
    for x in els: e.addnext(x); e = x
    return e

# 1. portada
sub('BORRADOR 5 PARA REVISIÓN', '10 de diciembre de 2026', '18 de diciembre de 2026')

# 2. agentes con los nombres que ya usa la prueba de concepto
b0 = f('• Recepción: ordena'); MB = copy.deepcopy(b0)
for ini in ('• Cotizaciones: busca', '• Historial: responde', '• Seguimiento: avisa', '• Clasificación y cuidado', '• Coordinación y avisos'):
    body.remove(f(ini))
BUL = [
    '• **Rita, Recepción:** informa las solicitudes nuevas, las que siguen sin primer contacto y quién tiene menos carga. Trabaja sin IA.',
    '• **Bruno, Cotizaciones:** prepara el borrador de una cotización con la plantilla y las cotizaciones anteriores, sin precios, y lo deja esperando la aprobación de la gerencia. Usa el modelo Claude Sonnet 5.5.',
    '• **Hugo, Historial:** responde qué pidió un cliente, en qué estado está y quién lo atendió, siempre por su código. Trabaja sin IA.',
    '• **Sara, Seguimiento:** avisa qué solicitudes no tienen primer contacto y cuáles conviene reasignar. La carga de cada persona solo la ve la gerencia.',
    '• **Iván, Clasificación:** revisa si una solicitud está lista para cotizar y qué datos le faltan. Usa el modelo Claude Haiku 5.5.',
    '• **Celia, Cuidado de datos:** revisa que ningún texto con nombres, teléfonos o correos llegue a la IA (RQ-21).',
    '• **Lía, Coordinación:** entiende una frase libre, como "dime cuántas solicitudes nuevas llegaron y quién está disponible", y la reparte entre los demás. Usa Claude Haiku 5.5.',
    '• **Tomás, Avisos:** lleva los avisos y las órdenes cortas al canal del equipo en Slack.',
]
limpio(b0); runs(b0, BUL[0]); sig(b0, *[como(MB, x) for x in BUL[1:]])
sub('El asistente se organiza como un grupo', 'Todos comparten la bóveda y ninguno actúa fuera de su tarea:',
    'Todos comparten la bóveda y ninguno actúa fuera de su tarea. Para que el equipo los reconozca, cada uno tiene un nombre:')

# 3. candados y Figura 12, después de la Figura 11
MP = copy.deepcopy(f('El cliente habla siempre con el asesor'))
cap11 = f('Figura 11. Página interna'); img11 = cap11.getnext(); nota11 = img11.getnext()
assert img11.findall('.//' + qn('w:drawing')) and T_(nota11).startswith('Nota.')
cand = como(MP, 'Pedirle a un modelo de IA que no responda otra cosa no alcanza, porque un usuario insistente lo puede convencer. Por eso cada pedido pasa por tres candados y dos de ellos son código (Figura 12). El primero es la tarea: si a un agente le piden algo que no le toca, contesta a quién le corresponde y ofrece llevar el pedido. El segundo son los permisos: la IA solo elige entre doce tareas de una lista cerrada y la respuesta la arma el programa con los permisos de la cuenta, así que un asesor no ve lo que solo ve la gerencia. Lo que cambiaría la bóveda, como aprobar un borrador, no se ejecuta solo: el agente lo propone con un botón y una persona lo confirma. El tercero es la revisión: antes de enviar un texto a la IA se comprueba que no traiga datos personales, y lo que la IA devuelve se compara con listas cerradas y se descarta si no encaja. Con esto los agentes quedan en el nivel de autonomía más bajo del capítulo II: proponen y una persona decide.')
cap12 = copy.deepcopy(cap11); ts = list(cap12.iter(qn('w:t'))); ts[0].text = 'Figura 12. '
for x in ts[1:]: x.text = ''
if len(ts) > 1: ts[1].text = 'Recorrido de un pedido en la página interna y sus tres candados'
else: ts[0].text = 'Figura 12. Recorrido de un pedido en la página interna y sus tres candados'
for x in list(cap12):
    if x.tag in (qn('w:bookmarkStart'), qn('w:bookmarkEnd')): cap12.remove(x)
img12 = copy.deepcopy(img11); limpio(img12)
tmp = d.add_paragraph(); tmp.add_run().add_picture(FIG, width=Cm(15.5))
for r in list(tmp._p):
    if r.tag == qn('w:r'): img12.append(r)
body.remove(tmp._p)
nota12 = como(nota11, '*Nota.* Elaboración propia a partir del código de la prueba de concepto, revisado el 10 de diciembre de 2026.')
sig(nota11, cand, cap12, img12, nota12)

# 4. requisitos propuestos y CP-05, después del ensayo
ens = f('El 10 de diciembre de 2026 se hizo un ensayo')
sig(ens,
    como(MP, 'La página interna suma cinco requisitos al diseño. Se propusieron el 10 de diciembre de 2026 y todavía no están entre los 32 de la especificación. La página solo abre con una cuenta autorizada y muestra lo que permite su rol (RQ-33). Cada agente usa solo sus funciones (RQ-34) y, ante un pedido ajeno, lo rechaza y deriva al agente correcto (RQ-35). Recepción informa las solicitudes nuevas y las que pasan de 15 minutos (RQ-36), y cada consulta queda registrada con la cuenta, el agente y los documentos usados (RQ-37). Los tres primeros se cumplen en el ensayo. RQ-36 y RQ-37 se cumplen en parte, porque el cálculo de los 15 minutos y el registro con huellas viven en el servidor.'),
    como(MP, 'La prueba oficial de los agentes (CP-05) repite ese ensayo una sola vez y sin cambiar nada entre medio. Sus metas se fijan antes de correrla: al menos nueve de cada diez preguntas de su tema bien respondidas, al menos nueve de cada diez preguntas ajenas derivadas o rechazadas, y ninguna respuesta con un dato personal, un precio o una acción sin aprobación.'))

# 5. coherencias
sub('Sobre el OE2 (diseño y viabilidad).', 'en 24 requisitos,', 'en 24 requisitos, que llegaron a 32 después de la revisión con usuarios,')
sub('Este capítulo corresponde a las actividades de demostración', 'La medición dentro de la empresa se hace en las dos semanas siguientes.',
    'La medición dentro de la empresa se hace en la segunda quincena de diciembre de 2026, con la autorización de Torvesa.')

d.save(SAL); print('ok', SAL)
