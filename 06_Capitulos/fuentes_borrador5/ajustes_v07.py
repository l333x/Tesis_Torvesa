# Borrador 5 v0.7 (23-dic): título aprobado por el Consejo de Carrera, trabajos de titulación cercanos (verificados),
# tabla de cumplimiento de objetivos, límites del registro y regla para datos faltantes. No agrega resultados.
# Uso: ajustes_v07.py entrada_v06.docx salida_v07.docx ; luego exportar_v04.ps1 salida_v07.docx
import copy, re, sys
import docx, docx.shared
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

d = docx.Document(sys.argv[1]); SAL = sys.argv[2]
T_ = lambda e: ''.join(x.text or '' for x in e.iter(qn('w:t')))
def todos():
    return [e for e in d.element.body.iter(qn('w:p')) if not Paragraph(e, d).style.name.lower().startswith('toc')]
def f(ini):
    L = [e for e in todos() if T_(e).startswith(ini)]
    assert len(L) == 1, ('no está o repetido', ini, len(L)); return L[0]
def cambia(e, a, b):
    t = T_(e); assert t.count(a) == 1, (t[:60], a, t.count(a))
    k = t.index(a); pos = 0; h = False
    for x in e.iter(qn('w:t')):
        s = pos; L = len(x.text or ''); pos += L
        if pos <= k or s >= k + len(a): continue
        i = max(0, k - s); j = min(L, k + len(a) - s)
        x.text = x.text[:i] + ('' if h else b) + x.text[j:]; x.set(qn('xml:space'), 'preserve'); h = True
sub = lambda ini, a, b: cambia(f(ini), a, b)
def nuevo(m, texto):  # copia el formato de m con otro texto
    n = copy.deepcopy(m); ts = list(n.iter(qn('w:t'))); ts[0].text = texto; ts[0].set(qn('xml:space'), 'preserve')
    for x in ts[1:]: x.text = ''
    for t in ('w:bookmarkStart', 'w:bookmarkEnd'):
        for b in list(n.iter(qn(t))): b.getparent().remove(b)
    return n
def tras(e, m, texto): n = nuevo(m, texto); e.addnext(n); return n

# 1. Título aprobado
sub('DISEÑO DE UN SISTEMA DE AUTOMATIZACIÓN', T_(f('DISEÑO DE UN SISTEMA DE AUTOMATIZACIÓN')),
    'DESARROLLO DE UN SISTEMA DE AUTOMATIZACIÓN PARA LA GESTIÓN COMERCIAL EN LA CONSTRUCTORA TORVESA DE LA CIUDAD DE QUITO')
sub('Este trabajo diseña un sistema', 'Este trabajo diseña un sistema', 'Este trabajo desarrolla un sistema')
sub('This work designs', 'This work designs', 'This work develops')
sub('Palabras claves:', 'Palabras claves:', 'Palabras clave:')
sub('De ahí sale el motivo', 'Por eso diseñamos un sistema', 'Por eso desarrollamos un sistema')
sub('Diseñar un sistema de automatización', 'Diseñar un sistema', 'Desarrollar un sistema')
sub('• OE2, diseño. Define', 'Define el sistema que nombra el objetivo general.', 'Define cómo es el sistema que se desarrolla.')

# 2. Trabajos de titulación cercanos
h = f('Antecedente propio: TEAMSLASH'); m = f('En el proyecto integrador desarrollamos')
nh = nuevo(h, 'Trabajos de titulación cercanos'); h.addprevious(nh); e = nh
for t in [
 'En los repositorios de las universidades del país hay tres trabajos de 2026 que se acercan al nuestro. Avila Lita (2026) desarrolló un módulo de CRM que registra las conversaciones de WhatsApp de una empresa de Ibarra. La inteligencia artificial propone los datos del cliente y una persona los confirma o los descarta, porque la información se presenta como sugerencia y no como dato definitivo (p. 110). El autor también aclara que sus resultados no permiten afirmar que el procesamiento automático mejoró la información (p. 119) y que usarlo en producción pide más pruebas con usuarios reales (p. 125).',
 'Saravia Avila (2026) construyó un sistema de agentes que responde preguntas con los documentos de una organización. De 50 preguntas, 42 respuestas fueron correctas, el 84 % (p. 77). Gallardo Camacho (2026) hizo un asistente para la normativa de su universidad y recomienda que cada respuesta cite el artículo o la sección de donde sale (p. 64).',
 'De los tres tomamos una misma idea, que la inteligencia artificial propone y la persona decide. Nuestro trabajo la lleva a las cotizaciones de una constructora pequeña y le agrega un registro que muestra si alguien alteró el historial.']:
    e = tras(e, m, t)
for ini, r in [('AlQershi', None), ('Banco Central del Ecuador. (2026a)', 'Avila Lita, S. D. (2026). Módulo CRM inteligente para el registro automatizado de interacciones provenientes de mensajería digital [Trabajo de titulación, Pontificia Universidad Católica del Ecuador]. Repositorio PUCE. https://repositorio.puce.edu.ec/handle/123456789/49573')]:
    if r: x = f(ini); x.addprevious(nuevo(x, r))
def ref(r):  # orden alfabético dentro de las referencias
    ini = f('REFERENCIAS BIBLIOGRÁFICAS'); L = []; x = ini.getnext()
    while x is not None and T_(x) != 'ANEXOS':
        if x.tag == qn('w:p') and T_(x).strip(): L.append(x)
        x = x.getnext()
    s = next(y for y in L if T_(y).lower() > r.lower()); s.addprevious(nuevo(s, r)); return T_(s)[:40]
print('antes de:', ref('Gallardo Camacho, G. M. (2026). Desarrollo de un prototipo de un asistente de inteligencia artificial para documentación normativa de la PUCE [Trabajo de titulación, Pontificia Universidad Católica del Ecuador]. Repositorio PUCE. https://repositorio.puce.edu.ec/handle/123456789/48698'))
print('antes de:', ref('Saravia Avila, B. A. (2026). Diseño e implementación de un sistema agéntico para la gestión de conocimiento con inteligencia artificial generativa [Tesis de maestría, Pontificia Universidad Católica del Ecuador]. Repositorio PUCE. https://repositorio.puce.edu.ec/handle/123456789/49115'))

# 3. Datos faltantes y límites
sub('Los datos se procesan en Python', T_(f('Los datos se procesan en Python')), T_(f('Los datos se procesan en Python')).rstrip() + ' Si a un caso le falta un dato, no se completa ni se estima: se informa cuántos casos se pudieron calcular sobre el total.')
x = f('Las limitaciones son las declaradas en el capítulo I')
cambia(x, T_(x), 'Las limitaciones son las declaradas en el capítulo I: un solo caso, sin grupo de control, pruebas con datos ficticios y con personas de fuera de la empresa, y los autores como ejecutores de los casos de prueba. Los datos financieros de la empresa siguen siendo supuestos.')
tras(x, x, 'El registro también tiene un límite. La verificación compara cada evento con el anterior, así que detecta un cambio en medio de la cadena. No detecta tres casos: que alguien borre los últimos eventos, que cambie el último y vuelva a calcular su huella, o que rehaga todas las huellas desde el inicio. Para notarlo hay que anotar cada cierto tiempo la última huella en un lugar fuera del sistema, y así se recomienda a la empresa.')
x = f('• Medir cada lunes el tiempo de primer contacto')
tras(x, x, '• Guardar cada semana la última huella del registro fuera del sistema, por ejemplo en el reporte de la gerencia, para poder comprobar que nadie rehízo el historial.')

# 4. Cumplimiento de los objetivos (tabla 22), antes de la discusión
F = [['Objetivo', 'Evidencia al 23 de diciembre de 2026', 'Estado', 'Qué falta'],
 ['OE1. Diagnóstico', 'Proceso actual, censo a cinco personas, dos entrevistas y cinco puntos críticos (capítulo IV)', 'En parte', 'Línea base de tiempos y de clientes perdidos, con fechas que entrega la empresa'],
 ['OE2. Diseño y viabilidad', '32 requisitos, proceso con el sistema, componentes, controles de datos y análisis económico (capítulo IV)', 'Cumplido', 'Cambiar los supuestos por datos de la empresa'],
 ['OE3. Prototipo', '27 de los 32 requisitos funcionan con datos ficticios (Tabla 9)', 'Cumplido con pendientes', 'Los requisitos que siguen abiertos en la Tabla 9'],
 ['OE4. Evaluación', 'Casos, criterios y protocolo listos (Tablas 18 y 20)', 'En curso', 'Resultados de los tres casos de prueba y de la prueba de uso'],
 ['OE5. Documentación', 'Manual de uso y lineamientos de información (Anexo 13)', 'En curso', 'Entrega al equipo de Torvesa']]
hd = f('Discusión y limitaciones'); rot = next(e for e in todos() if T_(e).startswith('Tabla 21. Zonas') and Paragraph(e, d).style.name == 'RotuloTabla')
base = f('De lo probado hasta ahora salen tres puntos'); nota = f('Nota. Elaboración propia. Pruebas del 8 de noviembre')
nh = nuevo(hd, 'Cumplimiento de los objetivos'); hd.addprevious(nh)
p = tras(nh, base, 'La Tabla 22 resume qué objetivo tiene evidencia y qué falta para cerrarlo. Los resultados que todavía no existen se dicen como pendientes.')
r = tras(p, rot, 'Tabla 22. Cumplimiento de los objetivos específicos')
tb = copy.deepcopy(d.tables[19]._tbl); r.addnext(tb)
from docx.table import Table
t = Table(tb, d)
while len(t.rows) > len(F): tb.remove(t.rows[-1]._tr)
while len(t.rows) < len(F): tb.append(copy.deepcopy(t.rows[-1]._tr))
for fila, R in zip(t.rows, F):
    for c, s in zip(fila.cells, R):
        for q in c.paragraphs[1:]: q._p.getparent().remove(q._p)
        ts = list(c._tc.iter(qn('w:t'))); ts[0].text = s; ts[0].set(qn('xml:space'), 'preserve')
        for y in ts[1:]: y.text = ''
W = [1900, 3300, 1500, 2350]; g = tb.find(qn('w:tblGrid')); tot = sum(int(c.get(qn('w:w'))) for c in g); W = [int(w * tot / sum(W)) for w in W]
for c, w in zip(g, W): c.set(qn('w:w'), str(w))
for fila in t.rows:
    for c, w in zip(fila.cells, W): c.width = docx.shared.Twips(w)
tb.addnext(nuevo(nota, 'Nota. Elaboración propia.'))

# 5. Punto y coma: se parte en dos oraciones o pasa a coma
def pc(a, b):
    L = [e for e in todos() if a in T_(e)]; assert len(L) == 1, (a, len(L)); cambia(L[0], a, b)
for a, b in [
 ('ocho personas; la validación', 'ocho personas. La validación'), ('eight people; the validation', 'eight people. The validation'),
 ('en la empresa; ese efecto', 'en la empresa. Ese efecto'), ('los clientes; en el diseño', 'los clientes. En el diseño'), ('del diagnóstico; y en la evaluación', 'del diagnóstico. En la evaluación'),
 ('la encuesta; los indicadores', 'la encuesta. Los indicadores'), ('la gerencia; para la validación', 'la gerencia. Para la validación'),
 ('otro compañero; se registran', 'otro compañero. Se registran'), ('a la nube; los datos', 'a la nube. Los datos'), ('cuando puede; si no puede', 'cuando puede. Si no puede'),
 ('propia empresa; el censo', 'propia empresa. El censo'), ('debe cumplir; de esa relación', 'debe cumplir. De esa relación'), ('24 requisitos; la versión', '24 requisitos. La versión'),
 ('del proyecto; por eso', 'del proyecto. Por eso'), ('del cliente; el resto', 'del cliente. El resto'), ('desde la ficha; el asistente', 'desde la ficha. El asistente'), ('antes de enviarlo; el sistema', 'antes de enviarlo. El sistema'),
 ('de diseño; se medirán', 'de diseño. Se medirán'), ('de la oficina; lo que cambia', 'de la oficina. Lo que cambia'), ('del diseño; este trabajo', 'del diseño. Este trabajo'),
 ('(bóveda); el Premium', '(bóveda). El Premium'), ('USD 1.852; se tratan', 'USD 1.852. Se tratan'), ('límite de 25 %; el Estándar', 'límite de 25 %. El Estándar'),
 ('esa autorización; por eso', 'esa autorización. Por eso'), ('la cotización; el teléfono', 'la cotización. El teléfono'), ('como tales; cada uno', 'como tales. Cada uno'),
 ('de 2026; al 21 de diciembre ninguno se ha corrido y sus resultados', 'de 2026. Al 23 de diciembre ninguno se ha corrido y sus resultados'),
 ('intercuartílico; si el número', 'intercuartílico. Si el número'), ('las pruebas; los de 30', 'las pruebas. Los de 30'), ('un aporte; uno desfavorable', 'un aporte. Uno desfavorable'),
 ('de la empresa; por eso este objetivo', 'de la empresa. Por eso este objetivo'), ('sobre TEAMSLASH; 19 de los', 'sobre TEAMSLASH. De esos, 19 de los'), ('hoy pierde; esta cifra', 'hoy pierde. Esta cifra')]:
    pc(a, b)
d.save(SAL); print('guardado', SAL)
