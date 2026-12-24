# Borrador 5 v0.10 (23-dic): suma costos fijos y variables, punto de equilibrio y costo por empresa según la escala
# (Tabla 19 nueva; las tablas 19 a 24 pasan a 20 a 25). Cifras del modelo financiero v0.3, hojas 2, 3 y 10.
# Uso: ajustes_v10.py entrada_v09.docx salida_v10.docx modelo.xlsx ; luego exportar_v04.ps1 salida_v10.docx
import copy, re, sys
import docx, openpyxl
from docx.oxml.ns import qn
from docx.shared import Twips
from docx.table import Table
from docx.text.paragraph import Paragraph

d = docx.Document(sys.argv[1]); SAL = sys.argv[2]
T_ = lambda e: ''.join(x.text or '' for x in e.iter(qn('w:t')))
def todos(): return [e for e in d.element.body.iter(qn('w:p')) if not Paragraph(e, d).style.name.lower().startswith(('toc', 'table of', 'tabla de il'))]
def f(ini):
    L = [e for e in todos() if T_(e).startswith(ini)]
    assert len(L) == 1, ('no está o repetido', ini, len(L)); return L[0]
def pon(e, k, n, b):
    pos = 0; h = False
    for x in e.iter(qn('w:t')):
        s = pos; L = len(x.text or ''); pos += L
        if pos <= k or s >= k + n: continue
        i = max(0, k - s); j = min(L, k + n - s)
        x.text = x.text[:i] + ('' if h else b) + x.text[j:]; x.set(qn('xml:space'), 'preserve'); h = True
def cambia(e, a, b): t = T_(e); assert t.count(a) == 1, (t[:60], a, t.count(a)); pon(e, t.index(a), len(a), b)
def nuevo(m, texto):
    n = copy.deepcopy(m); ts = list(n.iter(qn('w:t'))); k = re.match(r'(Tabla \d+\.|Nota\.)( .*)', texto)
    p = [texto] if not k or len(ts) < 2 else [k[1], ' ', k[2].strip()] if len(ts) > 2 and not (ts[1].text or '').strip() else [k[1], k[2]]
    for x, s in zip(ts, p): x.text = s; x.set(qn('xml:space'), 'preserve')
    for x in ts[len(p):]: x.text = ''
    for t in ('w:bookmarkStart', 'w:bookmarkEnd'):
        for b in list(n.iter(qn(t))): b.getparent().remove(b)
    return n

# Cifras: salen del modelo, no se escriben a mano
w = openpyxl.load_workbook(sys.argv[3], data_only=True)
E = {r[0]: r[1:6] for r in w['10_Escalamiento'].iter_rows(values_only=True) if isinstance(r[0], int)}
u = lambda x, n=2: f'{x:,.{n}f}'.replace(',', '#').replace('.', ',').replace('#', '.')
fijo, var, tot, precio, queda = E[1]
assert abs(fijo + var - tot) < .01 and precio == 270
queda_c = precio - var; eq = fijo / (1 - var / precio); extra = E[2][1] - var
print('fijo', fijo, 'variable', var, 'contribución', queda_c, 'equilibrio', eq, eq / precio, 'empresa adicional', extra)

for e in todos():  # renumera 19 a 24
    for m in reversed(list(re.finditer(r'(?<=Tabla )\d+|(?<=Tablas )\d+ y \d+', T_(e)))):
        r = re.sub(r'\d+', lambda q: str(int(q[0]) + (int(q[0]) >= 19)), m[0])
        if r != m[0]: pon(e, m.start(), len(m[0]), r)

P = f('Con un solo cliente, solo el plan Premium'); RT = f('Tabla 18. Evaluación'); NT = f('Nota. Elaboración propia con el modelo financiero del Anexo 5. Antes del impuesto')
base = next(t._tbl for t in d.tables if T_(t._tbl).startswith('ConceptoEstándar')); vac = base.getnext(); assert T_(vac) == ''
viejo = f('El crecimiento del servicio a otras empresas')
def antes(x): viejo.addprevious(x); return x
modelo = f('Cómo se ofrece el sistema.')
a = nuevo(modelo, ''); ts = list(a.iter(qn('w:t'))); print('formatos del párrafo con título:', len(ts), [ (x.text or '')[:20] for x in modelo.iter(qn('w:t'))][:4])
ts[0].text = 'Costos fijos, variables y punto de equilibrio.'
ts[1].text = (f' De los USD {u(tot)} que cuesta al mes atender a Torvesa con el plan Premium, USD {u(fijo)} son fijos: el servidor, la página, la herramienta de programación, el dominio, el mantenimiento y la recuperación del levantamiento se pagan aunque no entre ninguna solicitud. '
  f'El resto, unos USD {u(var)}, es variable, porque depende de los usuarios de la bóveda, del consumo del servidor y de los borradores que se piden al asistente. Del precio de USD 270 quedan USD {u(queda_c)} para cubrir los costos fijos, así que el punto de equilibrio está en unos USD {u(eq, 0)} de ingresos al mes, el {u(100*eq/precio, 0)}\u00a0% de lo que paga un solo cliente. '
  'El plan cubre sus costos con Torvesa, pero con poca holgura, y si el cliente se retira los costos fijos quedan sin quien los pague.')
antes(a)
antes(nuevo(P, f'La Tabla 19 muestra qué pasaría con más empresas. Los costos fijos se reparten y cada empresa adicional suma unos USD {u(extra, 0)} al mes, contando una hora y media de soporte. Con dos empresas el costo por cada una baja de USD {u(tot, 0)} a USD {u(E[2][2], 0)}, y desde la décima la mejora es pequeña: entre 10 y 20 empresas solo baja USD {u(E[10][2]-E[20][2], 0)}. La ventaja de crecer está en los primeros clientes.'))
antes(nuevo(RT, 'Tabla 19. Costo mensual por empresa según el número de clientes, plan Premium, en dólares'))
tb = copy.deepcopy(next(t._tbl for t in d.tables if len(t.columns) == 5 and T_(t._tbl).startswith('Función')))
antes(tb); t = Table(tb, d)
F = [['Empresas', 'Costos fijos', 'Costos variables', 'Costo por empresa', 'Queda al mes']] + [[str(n), u(E[n][0]), u(E[n][1]), u(E[n][2]), u(E[n][4])] for n in (1, 2, 5, 10, 20)]
while len(t.rows) > len(F): tb.remove(t.rows[-1]._tr)
while len(t.rows) < len(F): t.rows[1]._tr.addnext(copy.deepcopy(t.rows[1]._tr))
for fila, R in zip(t.rows, F):
    for c, s in zip(fila.cells, R):
        x = list(c._tc.iter(qn('w:t'))); x[0].text = s
        for y in x[1:]: y.text = ''
g = tb.find(qn('w:tblGrid')); tw = sum(int(c.get(qn('w:w'))) for c in g)
for c in g: c.set(qn('w:w'), str(tw // 5))
for fila in t.rows:
    for c in fila.cells: c.width = Twips(tw // 5)
antes(copy.deepcopy(vac))
antes(nuevo(NT, 'Nota. Elaboración propia con el modelo financiero del Anexo 5. Es una simulación: supone el mismo precio de USD 270 para todas y que el mantenimiento general no aumenta. Las horas de soporte por empresa son un supuesto. “Queda al mes” es el ingreso menos los costos, antes de impuestos.'))
e = f('El precio es alto frente a la competencia'); cambia(e, ' Si el servicio llegara a 20 empresas, el costo por empresa bajaría a unos USD 59 al mes (Anexo 6).', '')
cambia(viejo, 'El crecimiento del servicio a otras empresas, con un techo de 20', 'El detalle del crecimiento, con un techo de 20 empresas')
print(T_(viejo))
for t in d.tables:
    for r in t.rows:
        pr = r._tr.get_or_add_trPr()
        if pr.find(qn('w:cantSplit')) is None: pr.insert(0, docx.oxml.OxmlElement('w:cantSplit'))
d.save(SAL); print('guardado')
