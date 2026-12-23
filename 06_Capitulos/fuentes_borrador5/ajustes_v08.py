# Borrador 5 v0.8 (23-dic): recursos y herramientas, casos de uso principales, permisos por rol y capturas del prototipo.
# La tabla de trazabilidad (Tabla 5 de la v0.7) pasa al Anexo 2. No agrega resultados de los casos de prueba.
# Uso: ajustes_v08.py entrada_v07.docx salida_v08.docx carpeta_capturas anexo2_trazabilidad.docx ; luego exportar_v04.ps1 salida_v08.docx
import copy, io, re, sys
import docx
from docx.oxml.ns import qn
from docx.shared import Cm, Twips
from docx.table import Table
from docx.text.paragraph import Paragraph
from PIL import Image

d = docx.Document(sys.argv[1]); SAL, CAP, ANX = sys.argv[2:5]
T_ = lambda e: ''.join(x.text or '' for x in e.iter(qn('w:t')))
def todos(): return [e for e in d.element.body.iter(qn('w:p')) if not Paragraph(e, d).style.name.lower().startswith(('toc', 'table of', 'tabla de il'))]
def f(ini):
    L = [e for e in todos() if T_(e).startswith(ini) and not re.search(r'\d$', T_(e)[-1:] if 'Tabla' in ini or 'Figura' in ini else '')]
    assert len(L) == 1, ('no está o repetido', ini, len(L)); return L[0]
def pon(e, k, n, b):  # reemplaza n caracteres desde k por b, sin tocar el formato
    pos = 0; h = False
    for x in e.iter(qn('w:t')):
        s = pos; L = len(x.text or ''); pos += L
        if pos <= k or s >= k + n: continue
        i = max(0, k - s); j = min(L, k + n - s)
        x.text = x.text[:i] + ('' if h else b) + x.text[j:]; x.set(qn('xml:space'), 'preserve'); h = True
def cambia(e, a, b): t = T_(e); assert t.count(a) == 1, (t[:60], a, t.count(a)); pon(e, t.index(a), len(a), b)
sub = lambda ini, a, b: cambia(f(ini), a, b)
def suma(ini, extra): e = f(ini); t = T_(e); pon(e, len(t) - 1, 1, t[-1] + ' ' + extra)
def escribe(n, texto):  # los rótulos y las notas llevan dos formatos: el comienzo y el resto
    ts = list(n.iter(qn('w:t'))); m = re.match(r'(Tabla \d+\.|Figura \d+\.|Nota\.)( .*)', texto)
    partes = [texto] if not m or len(ts) < 2 else [m[1], ' ', m[2].strip()] if len(ts) > 2 and not (ts[1].text or '').strip() else [m[1], m[2]]
    if m: assert len(ts) > 1, texto
    for x, s in zip(ts, partes): x.text = s; x.set(qn('xml:space'), 'preserve')
    for x in ts[len(partes):]: x.text = ''
def nuevo(m, texto):
    n = copy.deepcopy(m); escribe(n, texto)
    for t in ('w:bookmarkStart', 'w:bookmarkEnd'):
        for b in list(n.iter(qn(t))): b.getparent().remove(b)
    return n
def tras(e, m, texto): n = nuevo(m, texto); e.addnext(n); return n
def tabla(e, base, F, W):  # tabla nueva con el formato de una que ya existe
    tb = copy.deepcopy(base); e.addnext(tb); t = Table(tb, d)
    assert len(t.columns) == len(F[0]), (len(t.columns), len(F[0]))
    while len(t.rows) > len(F): tb.remove(t.rows[-1]._tr)
    while len(t.rows) < len(F): t.rows[1]._tr.addnext(copy.deepcopy(t.rows[1]._tr))
    for fila, R in zip(t.rows, F):
        for c, s in zip(fila.cells, R):
            for q in c.paragraphs[1:]: q._p.getparent().remove(q._p)
            ts = list(c._tc.iter(qn('w:t'))); ts[0].text = s; ts[0].set(qn('xml:space'), 'preserve')
            for y in ts[1:]: y.text = ''
    g = tb.find(qn('w:tblGrid')); tot = sum(int(c.get(qn('w:w'))) for c in g); w_ = [int(w * tot / sum(W)) for w in W]
    for c, w in zip(g, w_): c.set(qn('w:w'), str(w))
    for fila in t.rows:
        for c, w in zip(fila.cells, w_): c.width = Twips(w)
    return tb

# 1. La trazabilidad completa pasa al Anexo 2
from docx.table import Table as TT
T5 = d.tables[4]._tbl; assert 'RQ-01' in T_(T5) and 'TO-BE' in T_(T5)
A = docx.Document(); A.styles['Normal'].font.name = 'Times New Roman'
A.add_heading('Anexo 2. Trazabilidad de los requisitos frente al proceso con el sistema', 1)
A.add_paragraph('Esta tabla estaba en el capítulo IV hasta el borrador 5 v0.7. Muestra en qué tarea del proceso con el sistema (TO-BE) aparece cada uno de los 24 requisitos iniciales.')
filas = [[c.text for c in r.cells] for r in d.tables[4].rows if r.cells[0].text != 'Requisito']; filas.insert(0, ['Requisito', 'Dónde aparece en el TO-BE', 'Estado'])
at = A.add_table(0, 3); at.style = 'Table Grid'; at.autofit = False
for k, r in enumerate(filas):
    cs = at.add_row().cells
    for c, s, w in zip(cs, r, (6.5, 6.5, 3)):
        c.width = Cm(w); c.text = s
        if k == 0: c.paragraphs[0].runs[0].bold = True
nt = f('Nota. Elaboración propia a partir de las tablas de pasos'); A.add_paragraph(T_(nt)); A.save(ANX)
assert len(filas) == 25, len(filas)
rt = f('Tabla 5. Trazabilidad'); vac = T5.getnext(); assert T_(vac) == '' and vac.getnext() is nt
for x in (rt, vac, nt, T5): x.getparent().remove(x)
sub('Para comprobar que el proceso con el sistema', '(Tabla 5)', '(la tabla completa va en el Anexo 2)')

# 2. Renumera: 6 a 9 suman 1 (entran dos tablas y sale una); desde la 10 suman 2 (entra la de recursos)
def num(n): return n if n < 6 else n + 1 if n < 10 else n + 2
for e in todos():
    for m in reversed(list(re.finditer(r'(?<=Tabla )\d+|(?<=Tablas )\d+ y \d+', T_(e)))):
        r = re.sub(r'\d+', lambda q: str(num(int(q[0]))), m[0])
        if r != m[0]: pon(e, m.start(), len(m[0]), r)
print('menciones:', sorted({m for e in todos() for m in re.findall(r'Tablas? \d+(?: y \d+)?', T_(e))}, key=lambda s: int(re.findall(r'\d+', s)[0])))
RT = f('Tabla 3. Puntos'); NT = f('Nota. Elaboración propia. El segundo plazo de 15'); H3 = f('Los agentes del sistema'); P = f('El modelo conceptual (Figura 4)')
porT = lambda s: next(t._tbl for t in d.tables if T_(t._tbl).startswith(s))
B4, B3 = porT('RiesgoNivel'), porT('CarpetaQué guarda'); VAC = B3.getnext(); assert T_(VAC) == ''
def bloque(e, rot, base, F, W, nota):
    r = tras(e, RT, rot); t = tabla(r, base, F, W); v = copy.deepcopy(VAC); t.addnext(v); return tras(v, NT, nota)

# 3. Casos de uso principales y permisos, después del diagrama
n = f('Nota. Elaboración propia. CU-12')
p = tras(n, P, 'De los 12 casos, cuatro sostienen las metas del trabajo y la Tabla 5 los explica paso a paso. Un caso de uso dice qué hace una persona con el sistema, y un caso de prueba comprueba si eso funciona, por eso cada uno termina con la prueba que le corresponde. Los otros ocho van en el Anexo 3.')
n = bloque(p, 'Tabla 5. Casos de uso principales y prueba que los comprueba', B4, [
 ['Caso de uso', 'Quién lo usa', 'Qué pasa', 'Con qué se comprueba'],
 ['Recibir y atender una solicitud (CU-01, CU-02 y CU-04)', 'Cliente y asesor', 'El cliente llena el formulario y acepta el uso de sus datos. Llega un aviso al equipo, un asesor pulsa "Tomar" y queda como único responsable. El sistema guarda la hora', 'Prueba de uso (M6). El tiempo real (M1) se mide en la validación dentro de la empresa'],
 ['Preparar una cotización (CU-05)', 'Asesor y gerencia', 'El asesor pide el borrador. El asistente propone los rubros sin precios, hace preguntas y dice qué documentos usó. La gerencia lo aprueba o lo devuelve con una nota', 'CP-01 (M2)'],
 ['Consultar el historial de un cliente (CU-06)', 'Asesor y gerencia', 'La persona busca por código y ve las solicitudes, el estado, las notas y las cotizaciones. No aparecen el teléfono ni el correo', 'CP-02 (M4)'],
 ['Verificar el registro (CU-08)', 'Gerencia', 'El sistema vuelve a calcular las huellas y señala el evento que no coincide', 'CP-03 (M5)']],
 [1900, 1250, 3900, 2000], 'Nota. Elaboración propia a partir de los casos de uso versión 0.1 (2 de noviembre de 2026) y del prototipo revisado el 23 de diciembre de 2026.')
p = tras(n, P, 'Lo que cada persona puede hacer depende de su rol (Tabla 6). El permiso lo revisa el programa y no la inteligencia artificial, así que una pregunta insistente no lo cambia. Cuando un cliente llama y su asesor no está, la gerencia consulta la ficha o le reasigna el cliente a otra persona, que desde ese momento ve todo el historial.')
n = bloque(p, 'Tabla 6. Permisos de cada rol en el prototipo', B3, [
 ['Acción', 'Asesor', 'Gerencia'],
 ['Tomar una solicitud nueva', 'Sí', 'Sí'],
 ['Asignar o reasignar una solicitud', 'No', 'Sí'],
 ['Cambiar el estado y ver el contacto del cliente', 'Solo de las solicitudes a su cargo', 'Sí'],
 ['Consultar el historial', 'Solo de sus clientes', 'De todos'],
 ['Pedir un borrador de cotización', 'Solo de las solicitudes a su cargo', 'Sí'],
 ['Aprobar o devolver un borrador', 'No', 'Sí'],
 ['Ver los pendientes y la carga del equipo', 'No', 'Sí'],
 ['Dar o quitar acceso a una cuenta', 'No', 'Sí']],
 [4200, 2900, 1900], 'Nota. Elaboración propia a partir del código del prototipo, revisado el 23 de diciembre de 2026. El cliente no tiene cuenta: solo usa el formulario.')

# 4. El proceso decía que cualquiera atiende al cliente ajeno; el prototipo pide que la gerencia lo reasigne
sub('La segunda parte (Figura 6)', 'otra persona busca la ficha y lo atiende', 'la gerencia abre la ficha o se la reasigna a otra persona, que lo atiende')

# 5. Recursos y herramientas
nh = nuevo(H3, 'Recursos y herramientas'); H3.addprevious(nh)
p = tras(nh, P, 'La Tabla 11 reúne lo que se usó para construir y probar el prototipo. La comparación con otras alternativas y los costos están más adelante, en la selección de herramientas. El código no se copia en este documento porque lo que se evalúa es la solución para la empresa. Queda en los repositorios privados del proyecto, y aquí se explica con palabras y figuras qué hace cada parte.')
bloque(p, 'Tabla 11. Recursos y herramientas del prototipo', B3, [
 ['Grupo', 'Recurso', 'Para qué se usa'],
 ['Entrada de solicitudes', 'Página web (HTML, CSS y JavaScript) publicada en Vercel', 'Formulario del cliente, con el permiso para usar sus datos'],
 ['Servidor', 'Programa en JavaScript (Node.js y Express) alojado en Railway', 'Recibe la solicitud, revisa los permisos y guarda cada evento con su huella SHA-256'],
 ['Base de datos', 'PostgreSQL', 'Guarda las solicitudes, las cuentas y los eventos'],
 ['Avisos', 'Slack', 'Lleva los avisos y las órdenes cortas al celular o al computador del equipo'],
 ['Memoria comercial', 'Obsidian, con notas de texto', 'Fichas, historial, plantillas y tableros'],
 ['Agentes', 'Programas en Python y página interna', 'Conectan la bóveda con el asistente y muestran a los agentes'],
 ['Inteligencia artificial', 'Claude Sonnet 5.5 y Claude Haiku 5.5', 'Sonnet prepara los borradores. Haiku clasifica solicitudes y entiende frases libres'],
 ['Equipos', 'Un computador y celulares con Slack', 'En el computador funcionan la bóveda, los agentes y la página interna. En el celular se reciben los avisos'],
 ['Información', 'Informe del proyecto integrador, censo, dos entrevistas, encuesta Kano y dos plantillas de cotización', 'Base del diagnóstico, de los requisitos y de los borradores'],
 ['Datos de prueba', 'Solicitudes y clientes ficticios', 'Permiten probar sin exponer a personas reales'],
 ['Control de cambios', 'GitHub', 'Guarda cada versión del código y quién la hizo']],
 [1700, 3500, 3850], 'Nota. Elaboración propia a partir de los repositorios del proyecto, revisados el 23 de diciembre de 2026.')

# 6. Capturas del 22 de diciembre
def png(im): b = io.BytesIO(); im.save(b, 'PNG'); b.seek(0); return b
AB = lambda s: Image.open(f'{CAP}/{s}').convert('RGB')
def cambia_img(e, im, ancho):
    par, _ = d.part.get_or_add_image(png(im)); 
    for b in e.iter(qn('a:blip')): b.set(qn('r:embed'), par)
    cx, cy = int(Cm(ancho)), int(Cm(ancho * im.height / im.width))
    for x in list(e.iter(qn('wp:extent'))) + [y for y in e.iter(qn('a:ext')) if y.get('cx')]: x.set('cx', str(cx)); x.set('cy', str(cy))
r11 = f('Figura 11. Página interna'); I = r11.getnext(); N11 = I.getnext(); assert list(I.iter(qn('a:blip')))
of = AB('02_oficina_gerencia.jpg'); cambia_img(I, of.crop((0, 0, of.width, 900)), 15.5)
cambia(N11, 'Captura del 10 de diciembre de 2026, con datos ficticios.', 'Captura del 22 de diciembre de 2026, con datos ficticios. G01 y P08 son cuentas de prueba de la gerencia y de un asesor.')
k = [900]
def figura(e, rot, im, ancho, nota, alt):
    r = tras(e, r11, rot); i = copy.deepcopy(I); r.addnext(i); cambia_img(i, im, ancho)
    for x in list(i.iter(qn('wp:docPr'))) + list(i.iter(qn('pic:cNvPr'))): k[0] += 1; x.set('id', str(k[0])); x.set('descr', alt); x.set('name', rot[:9])
    return tras(i, N11, nota)
a = AB('05_bruno_borrador_sonnet.jpg').crop((1002, 130, 1386, 884)); b = AB('06_revision_antes_de_aprobar.jpg').crop((402, 180, 1024, 720))
b = b.resize((int(b.width * a.height / b.height * .78), int(a.height * .78)), Image.LANCZOS)
j = Image.new('RGB', (a.width + 40 + b.width, a.height), 'white'); j.paste(a, (0, 0)); j.paste(b, (a.width + 40, (a.height - b.height) // 2))
c = AB('07_hugo_deriva_y_rechaza_dato.jpg').crop((1002, 354, 1386, 732))
e = f('En la primera prueba, con una solicitud ficticia')
p = tras(e, P, 'La Figura 13 muestra el caso de uso de la cotización. A la izquierda, el asistente entrega los rubros, las preguntas para el cliente y los documentos que usó, sin precios. A la derecha, la gerencia revisa otro borrador y decide si lo aprueba o lo devuelve. Aprobar no envía nada al cliente. El borrador de la figura tardó 13,3 segundos, un poco menos que los de la Tabla 21.')
n = figura(p, 'Figura 13. Borrador del asistente (izquierda) y revisión de la gerencia (derecha)', j, 15.5, 'Nota. Elaboración propia. Capturas del 22 de diciembre de 2026, con datos ficticios. Son dos cotizaciones distintas.', 'Borrador de cotización sin precios y ventana de la gerencia con los botones Devolver y Aprobar')
p = tras(n, P, 'La Figura 14 muestra dos de los candados. Al agente del historial le piden un borrador, que no es su tarea, y contesta que eso lo hace Bruno. Después le piden el teléfono de un cliente y no lo entrega.')
figura(p, 'Figura 14. Un agente deriva un pedido ajeno y no entrega un dato personal', c, 7.5, 'Nota. Elaboración propia. Captura del 22 de diciembre de 2026, con una cuenta de asesor y datos ficticios.', 'Conversación en la que el agente Hugo deriva un pedido a Bruno y se niega a dar un teléfono')

# 7. Cómo se registra cada prueba y dónde va la evidencia
suma('Se diseñaron tres casos de prueba', 'De cada ejecución se anota la fecha, quién la hizo, qué se ingresó, qué se esperaba, qué salió y si cumple. Esa hoja va en el Anexo 14.')
sub('Nota. Elaboración propia a partir de los casos de prueba versión 0.1', 'que van completos en el Anexo 9.', 'que van completos en el Anexo 9. El código CP-04 no se usa: era otra forma de evaluar la usabilidad y se descartó al mantener la escala SUS.')
sub('La lista siguiente resume qué se aplica', 'Los instrumentos completos van en los anexos.', 'Los instrumentos completos van en el Anexo 1 y la evidencia de su aplicación, sin nombres ni datos de contacto, en el Anexo 14.')
x = f('Anexo 13. Manual de uso'); tras(x, x, 'Anexo 14. Evidencias: resumen del formulario Kano, resumen de las dos entrevistas sin nombres, hoja de resultados de los casos de prueba y capturas del prototipo.')
# 8. Rótulo y nota de la última tabla, que en la v0.7 quedaron con un solo formato
x = f('Tabla 24. Cumplimiento'); x.addprevious(nuevo(RT, T_(x))); x.getparent().remove(x)
x = f('Tabla 24. Cumplimiento').getnext()
while not T_(x).startswith('Nota.'): x = x.getnext()
x.addprevious(nuevo(NT, T_(x))); x.getparent().remove(x)
d.save(SAL); print('guardado')
