# Borrador 5 v0.11 (23-dic): fórmulas del VAN, la TIR, la relación beneficio/costo y la recuperación, con el flujo de caja (Tabla 19 nueva),
# y comparación con contratar solo Claude, capacitar o contratar a una persona (Tabla 17 nueva). Las tablas 17 a 25 cambian de número.
# Uso: ajustes_v11.py entrada_v10.docx salida_v11.docx modelo.xlsx ; luego exportar_v04.ps1 salida_v11.docx
import copy, re, sys
import docx, openpyxl
from docx.oxml import parse_xml
from docx.oxml.ns import qn
from docx.shared import Twips
from docx.table import Table
from docx.text.paragraph import Paragraph
d = docx.Document(sys.argv[1]); SAL = sys.argv[2]
T_ = lambda e: ''.join(x.text or '' for x in e.iter(qn('w:t')))
def todos(): return [e for e in d.element.body.iter(qn('w:p')) if not Paragraph(e, d).style.name.lower().startswith(('toc', 'table of', 'tabla de il'))]
def f(ini):
    L = [e for e in todos() if T_(e).startswith(ini)]; assert len(L) == 1, ('no está o repetido', ini, len(L)); return L[0]
def pon(e, k, n, b):
    pos = 0; h = False
    for x in e.iter(qn('w:t')):
        s = pos; L = len(x.text or ''); pos += L
        if pos <= k or s >= k + n: continue
        i = max(0, k - s); j = min(L, k + n - s); x.text = x.text[:i] + ('' if h else b) + x.text[j:]; x.set(qn('xml:space'), 'preserve'); h = True
def cambia(e, a, b): t = T_(e); assert t.count(a) == 1, (t[:60], a, t.count(a)); pon(e, t.index(a), len(a), b)
def nuevo(m, texto):
    n = copy.deepcopy(m); ts = list(n.iter(qn('w:t'))); k = re.match(r'(Tabla \d+\.|Nota\.)( .*)', texto)
    p = [texto] if not k or len(ts) < 2 else [k[1], ' ', k[2].strip()] if len(ts) > 2 and not (ts[1].text or '').strip() else [k[1], k[2]]
    for x, s in zip(ts, p): x.text = s; x.set(qn('xml:space'), 'preserve')
    for x in ts[len(p):]: x.text = ''
    for t in ('w:bookmarkStart', 'w:bookmarkEnd'):
        for b in list(n.iter(qn(t))): b.getparent().remove(b)
    return n
def titulado(m, a, b):
    n = nuevo(m, ''); ts = list(n.iter(qn('w:t'))); ts[0].text = a; ts[1].text = ' ' + b
    for x in ts[:2]: x.set(qn('xml:space'), 'preserve')
    return n
def tabla(molde, F, anchos):
    tb = copy.deepcopy(molde); t = Table(tb, d)
    while len(t.rows) > len(F): tb.remove(t.rows[-1]._tr)
    while len(t.rows) < len(F): t.rows[1]._tr.addnext(copy.deepcopy(t.rows[1]._tr))
    for fila, R in zip(t.rows, F):
        for c, s in zip(fila.cells, R):
            x = list(c._tc.iter(qn('w:t'))); x[0].text = s; x[0].set(qn('xml:space'), 'preserve')
            for y in x[1:]: y.text = ''
    g = tb.find(qn('w:tblGrid')); tw = sum(int(c.get(qn('w:w'))) for c in g); W = [int(tw * a / sum(anchos)) for a in anchos]
    for c, w in zip(g, W): c.set(qn('w:w'), str(w))
    for fila in t.rows:
        for c, w in zip(fila.cells, W): c.width = Twips(w)
    return tb
# ---- cifras, todas del modelo ----
w = openpyxl.load_workbook(sys.argv[3], data_only=True)
C = lambda hoja: {r[0].value if r[0].value else r[1].value: [c.value for c in r] for r in w[hoja].iter_rows() if (r[0].value or r[1].value)}
fc, ev, ing, pr, tor = C('6_Flujo_Caja'), C('7_Evaluacion'), C('4_Ingresos'), C('3_Precio'), C('8_Torvesa')
sup = {}
for r in w['Supuestos'].iter_rows(values_only=True):
    v = [x for x in r if x is not None]
    if len(v) > 7 and isinstance(v[0], str): sup[v[0]] = v[7] if not isinstance(v[7], str) else v[6]
num = lambda fila: [x for x in fila if isinstance(x, (int, float))]
u = lambda x, n=2: ('−' if x < 0 else '') + f'{abs(x):,.{n}f}'.replace(',', '#').replace('.', ',').replace('#', '.')
FN = num(fc['F5']); un = num(fc['F1']); am = num(fc['F2']); inv = -num(fc['F3'])[0]; kt = num(fc['F4'])[-1]; ac = num(fc['F6']); G = num(ing['G4'])
i = .15; van = lambda r: sum(x / (1 + r) ** t for t, x in enumerate(FN)); fac = [1 / (1 + i) ** t for t in range(4)]; VA = [x * k for x, k in zip(FN, fac)]
V = van(i); assert abs(V - num(ev['V1'])[0]) < .01; r1, r2 = .24, .25; v1, v2 = van(r1), van(r2); assert v1 > 0 > v2
tir = r1 + (r2 - r1) * v1 / (v1 - v2); assert abs(tir - num(ev['V2'])[0]) < 1e-4, (tir, ev['V2'])
VI = sum(x / (1 + i) ** (t + 1) for t, x in enumerate(G)); EG = [g - a - b for g, a, b in zip(G, un, am)]; VE = inv + sum(x / (1 + i) ** (t + 1) for t, x in enumerate(EG)); bc = VI / VE; assert abs(bc - num(ev['V5'])[0]) < 1e-6
pri = 24 + 12 * -ac[2] / FN[3]; assert abs(pri - num(ev['V4'])[0]) < .01; ir = (inv + V) / inv
hora = num(tor['T1'])[0]; impS, impP = num(pr['PR6'])[:2]; capT = sup['usuarios'] * sup['horas_capacitacion'] * hora; obra = sup['valor_obra'] * sup['margen_obra']; hm = sup['horas_mant_std'] + sup['horas_mant_prem']; hi = sup['horas_impl_std'] + sup['horas_impl_prem']
assert (sup['usuarios'], hm, hi) == (5, 7, 28), (sup['usuarios'], hm, hi)
PRO, TEAM = 20, 20 * 5; mT = TEAM + hm * hora; a3 = lambda mes, ini=0: mes * 36 + ini
O = [('Claude Pro, una sola persona', PRO, a3(PRO)), ('Claude Team, cinco personas y un responsable interno', mT, a3(mT, hi * hora + capT)), ('Contratar a una persona a medio tiempo', 80 * hora, a3(80 * hora)), ('Plan Estándar de TEAMSLASH', 175, a3(175, impS + capT)), ('Plan Premium de TEAMSLASH', 270, a3(270, impP + capT))]
dif = O[4][2] - O[1][2]; ob = dif / 3 / obra
print('hora', hora, 'opciones', O, 'dif', dif, 'obras/año', ob, 'TIR', tir, v1, v2, 'BC', bc, VI, VE, 'IR', ir, 'rec', pri)
# ---- numeración ----
mapa = lambda n: n if n < 17 else 18 if n == 17 else 20 if n == 18 else n + 2
for e in todos():
    for m in reversed(list(re.finditer(r'(?<=Tabla )\d+|(?<=Tablas )\d+ y \d+', T_(e)))):
        r = re.sub(r'\d+', lambda q: str(mapa(int(q[0]))), m[0])
        if r != m[0]: pon(e, m.start(), len(m[0]), r)
# ---- ecuaciones de Word ----
M = 'xmlns:m="http://schemas.openxmlformats.org/officeDocument/2006/math" xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"'
R = lambda s: f'<m:r><m:rPr><m:sty m:val="p"/></m:rPr><w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math"/><w:sz w:val="22"/></w:rPr><m:t xml:space="preserve">{s}</m:t></m:r>'
FR = lambda a, b: f'<m:f><m:num>{a}</m:num><m:den>{b}</m:den></m:f>'; SB = lambda a, b: f'<m:sSub><m:e>{R(a)}</m:e><m:sub>{R(b)}</m:sub></m:sSub>'; SP = lambda a, b: f'<m:sSup><m:e>{R(a)}</m:e><m:sup>{R(b)}</m:sup></m:sSup>'
SU = lambda x: f'<m:nary><m:naryPr><m:chr m:val="∑"/><m:limLoc m:val="undOvr"/></m:naryPr><m:sub>{R("t=1")}</m:sub><m:sup>{R("3")}</m:sup><m:e>{x}</m:e></m:nary>'
EC = lambda s: parse_xml(f'<w:p {M}><w:pPr><w:keepLines/><w:spacing w:before="80" w:after="80" w:line="240" w:lineRule="auto"/><w:jc w:val="center"/></w:pPr><m:oMathPara><m:oMathParaPr><m:jc m:val="center"/></m:oMathParaPr><m:oMath>{s}</m:oMath></m:oMathPara></w:p>')
# ---- moldes ----
par = f('Que el VAN del Premium'); modelo = f('Cómo se ofrece el sistema.'); RT = f('Tabla 20. Evaluación'); NT = f('Nota. Elaboración propia con el modelo financiero del Anexo 5. Antes del impuesto')
cuatro = next(t._tbl for t in d.tables if T_(t._tbl).startswith('IndicadorPesimista')); cinco = next(t._tbl for t in d.tables if T_(t._tbl).startswith('EmpresasCostos')); vac = next(t._tbl for t in d.tables if T_(t._tbl).startswith('ConceptoEstándar')).getnext(); assert T_(vac) == ''
# ---- 1. frente a Claude ----
caro = f('El precio es alto frente a la competencia'); sig = caro.getnext()
def antes(x): sig.addprevious(x)
antes(titulado(modelo, 'Comparación con contratar solo Claude.', f'La pregunta más directa que puede hacer la empresa es por qué pagar USD 270 al mes si una cuenta individual de Claude cuesta USD 20 (Anthropic, s. f.). La respuesta depende de lo que necesite. La cuenta individual sirve a una persona que redacta mejor o más rápido, pero no recibe solicitudes, no avisa cuando un cliente lleva 15 minutos sin respuesta y no deja un registro común. Para que las cinco personas trabajen con sus propias cuentas existe el plan Team, de USD 20 por persona al mes con pago anual, que por defecto no usa el contenido de la empresa para entrenar los modelos (Anthropic, s. f.). Aun así, alguien de la empresa tendría que preparar las plantillas, ordenar los documentos y mantenerlos al día (Tabla 17).'))
antes(nuevo(RT, 'Tabla 17. Costo de cinco alternativas para Torvesa, en dólares sin IVA'))
R17 = ['No recibe solicitudes ni avisa; una sola cuenta', 'No trae formulario, alerta de 15 minutos ni registro verificable', 'Atiende solo en su horario; el historial depende de lo que anote', 'No trae el asistente para cotizar', 'Depende de un proveedor pequeño']
antes(tabla(cuatro, [['Alternativa', 'Costo al mes', 'Costo a tres años', 'Qué deja sin resolver']] + [[a, u(m, 0), u(t, 0), s] for (a, m, t), s in zip(O, R17)], [30, 13, 16, 41])); antes(copy.deepcopy(vac))
antes(nuevo(NT, f'Nota. Elaboración propia con el modelo financiero del Anexo 5 y los precios de Anthropic (s. f.) con pago anual en Team y mensual en Pro. La hora del personal de Torvesa se valora en USD {u(hora)}. Es un supuesto que el responsable interno dedica las mismas horas que TEAMSLASH, 28 para preparar el sistema y 7 al mes para mantenerlo. Los planes de TEAMSLASH y el de Claude Team incluyen cuatro horas de capacitación por persona. Medio tiempo son 80 horas al mes.'))
antes(nuevo(par, f'Con estos supuestos, el Premium cuesta USD {u(dif, 0)} más que Claude Team en tres años. Esa diferencia se paga si el primer contacto a tiempo y el seguimiento recuperan unas {u(ob, 1)} obras al año que Claude por sí solo no recuperaría. Si la empresa solo quiere redactar cotizaciones, si las atiende una sola persona o si recibe pocas solicitudes, le conviene una licencia con capacitación, y así se le debe decir. El sistema se justifica cuando varias personas comparten clientes y hace falta saber quién respondió, cuándo y con qué documento. Claude es también el modelo que usa el asistente, así que lo que se cobra no es la inteligencia artificial, sino el proceso que se arma a su alrededor.'))
# ---- 2. fórmulas ----
eva = f('Tabla 20. Evaluación'); ini = f('Resultados para TEAMSLASH.'); cambia(ini, ' La Tabla 20 resume la evaluación.', ' La Tabla 19 muestra el flujo de caja del plan Premium y el valor de cada año traído a hoy.')
sig = eva
antes(nuevo(RT, 'Tabla 19. Flujo de caja del plan Premium con un solo cliente, escenario base, en dólares'))
fila = lambda n, L, dec=2: [n] + [u(x, dec) if x is not None else '' for x in L]
antes(tabla(cinco, [['Concepto', 'Año 0', 'Año 1', 'Año 2', 'Año 3'], fila('Utilidad neta', [None] + un), fila('(+) Amortización', [None] + am), fila('(−) Inversión inicial', [-inv, None, None, None]), fila('(+) Capital de trabajo recuperado', [None, None, None, kt]), fila('Flujo neto', FN), fila('Factor al 15 %', fac, 4), fila('Valor actual', VA), fila('Flujo acumulado', ac)], [32, 17, 17, 17, 17])); antes(copy.deepcopy(vac))
antes(nuevo(NT, 'Nota. Elaboración propia con el modelo financiero del Anexo 5. La amortización se suma porque no es una salida de dinero. El factor es 1 ÷ (1 + 0,15) elevado al número del año. El valor actual es el flujo neto por el factor.'))
antes(titulado(modelo, 'Cómo se calcularon los indicadores.', 'Se siguió el orden de los estudios de factibilidad: primero el flujo de caja, luego la tasa de descuento y al final los indicadores. Es la misma secuencia que usa Ramírez Tacurí (2021, pp. 110–114) para una empresa de servicios de construcción en Quito. El valor actual neto (VAN) trae cada flujo a dinero de hoy y le resta la inversión:'))
I0 = SB('I', '0'); FNt = SB('FN', 't')
antes(EC(R('VAN = −') + I0 + R(' + ') + SU(FR(FNt, SP('(1+i)', 't')))))
antes(EC(R(f'VAN = −{u(inv)} + ') + FR(R(u(FN[1])), R('1,15')) + R(' + ') + FR(R(u(FN[2])), SP('1,15', '2')) + R(' + ') + FR(R(u(FN[3])), SP('1,15', '3')) + R(f' = {u(V)}')))
antes(nuevo(par, f'Aquí I₀ es la inversión inicial, FN es el flujo neto de cada año, i es la tasa de descuento y t es el año. Como el resultado es mayor que cero, el proyecto devuelve la inversión, rinde el 15\u00a0% pedido y deja USD {u(V, 0)} adicionales. La tasa interna de retorno (TIR) es la tasa que hace que ese VAN sea cero. No se despeja, se busca probando: con 24\u00a0% el VAN es de USD {u(v1)} y con 25\u00a0% es de −USD {u(-v2)}, así que está entre las dos y se afina con una regla de tres:'))
antes(EC(R('TIR = ') + SB('i', '1') + R(' + (') + SB('i', '2') + R(' − ') + SB('i', '1') + R(') × ') + FR(SB('VAN', '1'), SB('VAN', '1') + R(' − ') + SB('VAN', '2')) + R(' = 24 % + 1 % × ') + FR(R(u(v1)), R(f'{u(v1)} + {u(-v2)}')) + R(f' = {u(100 * tir, 1)} %')))
antes(nuevo(par, 'La relación beneficio/costo (B/C) divide los ingresos para los egresos, los dos traídos a hoy, y el período de recuperación (PR) busca el mes en que el flujo acumulado deja de ser negativo:'))
antes(EC(R('B/C = ') + FR(R('Ingresos actualizados'), R('Inversión + egresos actualizados')) + R(' = ') + FR(R(u(VI)), R(u(VE))) + R(f' = {u(bc)}')))
antes(EC(R('PR = 24 + 12 × ') + FR(R(u(-ac[2])), R(u(FN[3]))) + R(f' = {u(pri, 1)} meses')))
antes(nuevo(par, f'Ramírez Tacurí (2021, p. 113) calcula la relación de otra forma: divide el valor actual de los flujos para la inversión inicial. Con esa fórmula el Premium daría {u(ir)} en lugar de {u(bc)}. Las dos llevan a la misma decisión, pero no se pueden comparar entre sí, y aquí se usa la más exigente. La Tabla 20 resume la evaluación de los dos planes.'))
# ---- referencias ----
def ref(antes_de, texto, cursiva):
    m = f(antes_de); n = copy.deepcopy(m)
    for x in list(n):
        if x.tag != qn('w:pPr'): n.remove(x)
    p = Paragraph(n, d); mr = next(r for r in Paragraph(m, d).runs if r.text.strip()); a, b = texto.split(cursiva)
    for s, it in ((a, False), (cursiva, True), (b, False)):
        r = p.add_run(s)
        if mr._r.rPr is not None: r._r.insert(0, copy.deepcopy(mr._r.rPr))
        r.italic = it
    m.addprevious(n)
ref('Avila Lita, S. D.', 'Anthropic. (s. f.). Plans & pricing. Recuperado el 23 de diciembre de 2026, de https://claude.com/pricing', 'Plans & pricing')
ref('Redacción Primicias. (2025', 'Ramírez Tacurí, P. A. (2021). Proyecto de factibilidad para la creación de una empresa de ingeniería estructural dedicada a la consultoría (diseño y aprobación de planos) y construcción en la ciudad de Quito basados en la evaluación de desempeño sísmico de las estructuras [Tesis de maestría, Universidad Politécnica Salesiana]. Repositorio UPS. https://dspace.ups.edu.ec/handle/123456789/21511', 'Proyecto de factibilidad para la creación de una empresa de ingeniería estructural dedicada a la consultoría (diseño y aprobación de planos) y construcción en la ciudad de Quito basados en la evaluación de desempeño sísmico de las estructuras')
for t in d.tables:
    for r in t.rows:
        p = r._tr.get_or_add_trPr()
        if p.find(qn('w:cantSplit')) is None: p.insert(0, docx.oxml.OxmlElement('w:cantSplit'))
d.save(SAL); print('guardado')
