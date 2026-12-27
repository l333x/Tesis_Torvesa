# Borrador 5 v0.12 (24-dic): estado de resultados (Tabla 19 nueva), sensibilidad con precio fijo (Tabla 22 nueva), TIR y B/C para Torvesa,
# cómo clasifica Iván y qué agentes usan IA, y cuatro correcciones de coherencia de la revisión del 23-dic.
# Uso: ajustes_v12.py entrada_v11.docx salida_v12.docx modelo.xlsx ; luego exportar_v04.ps1 salida_v12.docx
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
# ---- cifras del modelo ----
w = openpyxl.load_workbook(sys.argv[3], data_only=True)
H = lambda h: {r[0].value: [c.value for c in r if isinstance(c.value, (int, float))] for r in w[h].iter_rows() if r[0].value}
er, fc, ev, tor, cos = H('5_Estado_Resultados'), H('6_Flujo_Caja'), H('7_Evaluacion'), H('8_Torvesa'), H('1_Inversion')
u = lambda x, n=2: ('−' if round(x, n) < 0 else '') + f'{abs(x):,.{n}f}'.replace(',', '#').replace('.', ',').replace('#', '.')
npv = lambda F, r=.15: sum(x / (1 + r) ** t for t, x in enumerate(F))
def irr(F):
    a, b = 0, 50; assert npv(F, a) > 0 > npv(F, b)
    for _ in range(200):
        m = (a + b) / 2; a, b = (m, b) if npv(F, m) > 0 else (a, m)
    return a
tar = er['E3'][1] / 84; KT = cos['I5'][-1]; FIR = cos['I2'][-1]; LEV = cos['I1'][-1]; nube, adm, impl, himpl = er['E2'][0], er['E6'][0], er['E1'][0] - er['E1'][1], er['E4'][0]
def ts(precio=270, n=nube, h=7, lev=LEV, anios=3):  # rehace estado de resultados y flujo con el precio quieto
    F = [-(lev + FIR + KT)]
    for y in (1, 2, 3):
        if y > anios: F.append(0); continue
        op = precio * 12 + (impl - himpl if y == 1 else 0) - n - h * tar * 12 - adm - lev / 3
        F.append(op - max(0, op) * .25 + lev / 3 + (KT if y == anios else 0))
    return npv(F)
assert abs(ts() - ev['V1'][0]) < .01, (ts(), ev['V1'])
tie, obr = tor['T8'][1], tor['T11'][1]; ini0 = tor['T13'][0]
def tv(t=1, o=1):
    b = (tie * t + obr * o) * 12; return [ini0, b * .7 - 3240, b - 3240, b - 3240]
assert abs(npv(tv()) - tor['T17'][0]) < .01
tirT = irr(tv()); BT = (tie + obr) * 12; bcT = (BT * .7 / 1.15 + BT / 1.15**2 + BT / 1.15**3) / (-ini0 + sum(3240 / 1.15**t for t in (1, 2, 3)))
a, b = 0, 2
for _ in range(100):
    m = (a + b) / 2; a, b = (m, b) if npv(tv(0, m)) < 0 else (a, m)
umb = a * tor['T9'][1] * 12
a, b = 7, 15
for _ in range(100):
    m = (a + b) / 2; a, b = (m, b) if ts(h=m) > 0 else (a, m)
hmax = a
a, b = 200, 270
for _ in range(100):
    m = (a + b) / 2; a, b = (m, b) if ts(precio=m) < 0 else (a, m)
pmin = a
print('TIR Torvesa', tirT, 'BC', bcT, 'umbral obras', umb, 'horas', hmax, 'precio', pmin, 'sin lev', ts(lev=0))
# ---- numeración: entran la 19 (estado de resultados) y la 22 (sensibilidad) ----
mapa = lambda n: n if n < 19 else n + 1 if n < 21 else n + 2
for e in todos():
    for m in reversed(list(re.finditer(r'(?<=Tabla )\d+|(?<=Tablas )\d+ y \d+', T_(e)))):
        r = re.sub(r'\d+', lambda q: str(mapa(int(q[0]))), m[0])
        if r != m[0]: pon(e, m.start(), len(m[0]), r)
# ---- moldes ----
par = f('Que el VAN del Premium'); modelo = f('Cómo se ofrece el sistema.'); RT = f('Tabla 21. Evaluación'); NT = f('Nota. Elaboración propia con el modelo financiero del Anexo 5. Antes del impuesto')
cuatro = next(t._tbl for t in d.tables if T_(t._tbl).startswith('IndicadorPesimista')); vac = next(t._tbl for t in d.tables if T_(t._tbl).startswith('ConceptoEstándar')).getnext(); assert T_(vac) == ''
sig = None
def antes(x): sig.addprevious(x)
# ---- 1. estado de resultados ----
ini = f('Resultados para TEAMSLASH.'); cambia(ini, 'La Tabla 20 muestra el flujo de caja del plan Premium y el valor de cada año traído a hoy.', 'La Tabla 19 muestra cuánto gana el servicio cada año con el plan Premium y la Tabla 20, el flujo de caja que sale de esa utilidad y su valor traído a hoy.')
sig = f('Tabla 20. Flujo de caja')
fl = lambda n, L: [n] + [u(x) for x in L]
serv = [x + y for x, y in zip(er['E3'], er['E4'])]
antes(nuevo(RT, 'Tabla 19. Estado de resultados del plan Premium con un solo cliente, escenario base, en dólares'))
antes(tabla(cuatro, [['Concepto', 'Año 1', 'Año 2', 'Año 3'], fl('Ingresos', er['E1']), fl('(−) Servicios en la nube', er['E2']), fl('(−) Horas de mantenimiento e implementación', serv), fl('Utilidad bruta', er['E5']), fl('(−) Gastos administrativos', er['E6']), fl('(−) Amortización del levantamiento', er['E7']), fl('Utilidad operacional', er['E8']), fl('(−) Impuesto a la renta, 25 %', er['E11']), fl('Utilidad neta', er['E12']), ['Margen neto'] + [u(100 * x, 1) + ' %' for x in er['E13']]], [43, 19, 19, 19])); antes(copy.deepcopy(vac))
antes(nuevo(NT, 'Nota. Elaboración propia con el modelo financiero del Anexo 5. El año 1 suma el pago único de la implementación. No hay participación de trabajadores porque los autores facturan como independientes y no tienen empleados.'))
# ---- 2. TIR y B/C de Torvesa ----
sig = f('El escenario pesimista es negativo'); x = nuevo(par, f'La TIR para Torvesa es de {u(100 * tirT, 0)}\u00a0% y la relación beneficio/costo es de {u(bcT)}. La TIR sale tan alta porque la empresa solo pone USD {u(-ini0, 0)} al inicio y paga lo demás mes a mes, así que se informa para completar el análisis, pero no sirve para decidir. Las cifras que sirven son el VAN y las obras que hay que recuperar. El umbral de 1,9 obras no cuenta que el primer año se logra solo una parte del beneficio, y si se suma ese arranque lento sube a {u(umb, 1)} obras al año.'); sig.addprevious(x)
# ---- 3. sensibilidad ----
sig = f('Costos fijos, variables y punto de equilibrio.')
antes(titulado(modelo, 'Sensibilidad con el precio quieto.', f'Para ver el riesgo real se dejó el precio en USD 270 y se cambió una sola cosa a la vez (Tabla 22). El servicio aguanta poco: el VAN llega a cero si el mantenimiento pasa de 7 a {u(hmax, 0)} horas al mes o si el precio baja a unos USD {u(pmin, 0)}, y es negativo si Torvesa se retira antes del tercer año.'))
antes(nuevo(RT, 'Tabla 22. Sensibilidad del plan Premium con el precio fijo en USD 270, en dólares'))
S = [('TEAMSLASH', 'Escenario base', ts()), ('TEAMSLASH', 'Los servicios en la nube suben 20 %', ts(n=nube * 1.2)), ('TEAMSLASH', 'El mantenimiento sube de 7 a 9 horas al mes', ts(h=9)), ('TEAMSLASH', 'El precio baja a USD 250', ts(precio=250)), ('TEAMSLASH', 'El cliente se retira al terminar el año 2', ts(anios=2)), ('TEAMSLASH', 'El cliente se retira al terminar el año 1', ts(anios=1)),
     ('Torvesa', 'Escenario base', npv(tv())), ('Torvesa', 'Solo cuentan las obras recuperadas, no el tiempo', npv(tv(0, 1))), ('Torvesa', 'Solo cuenta el tiempo, sin obras recuperadas', npv(tv(1, 0))), ('Torvesa', 'La mitad de las obras y sin contar el tiempo', npv(tv(0, .5)))]
lee = lambda v: 'En el límite' if abs(v) < 50 else 'Conviene' if v > 0 else 'No conviene'
antes(tabla(cuatro, [['Para quién', 'Qué cambia', 'VAN a tres años', 'Lectura']] + [[a, b, u(v, 0), lee(v)] for a, b, v in S], [17, 47, 18, 18])); antes(copy.deepcopy(vac))
antes(nuevo(NT, 'Nota. Elaboración propia con las fórmulas del modelo financiero del Anexo 5 y una tasa de 15 %. Se cambia un dato y los demás quedan como en el escenario base. Si el cliente se retira, se recupera el capital de trabajo y se pierde la parte del levantamiento que falta cobrar. "En el límite" es un VAN entre −50 y 50 dólares.'))
antes(nuevo(par, f'De aquí salen dos decisiones. Para los autores, el contrato debería ser de tres años o cobrar lo que falta del levantamiento si el cliente se retira antes, y las horas de mantenimiento tienen que registrarse desde el primer mes. Para Torvesa, el tiempo ahorrado apenas alcanza para pagar el sistema y no es dinero que entra, así que la decisión depende de recuperar obras. Las horas del levantamiento ya se trabajaron y no se recuperan si el servicio no se ofrece. Si no se cuentan, el VAN del Premium con el mismo precio sube a USD {u(ts(lev=0), 0)}, pero se incluyen para no mostrar un resultado mejor del que es.'))
# ---- 4. agentes ----
sig = f('El cliente habla siempre con el asesor')
antes(nuevo(par, 'De los ocho, solo tres tienen a la IA como parte de su tarea: Bruno, Iván y Lía. Los otros cinco trabajan con reglas, que responden más rápido, no cuestan por consulta y dan siempre el mismo resultado, y solo usan la IA cuando una frase no se entiende con esas reglas.'))
antes(titulado(modelo, 'Cómo se clasifica la información.', 'Cada solicitud entra con un código y queda enlazada con su cliente, sus cotizaciones y su plantilla. Sobre eso, Iván ordena lo que escribió el cliente en tres listas cerradas: el tipo de obra, según las plantillas que existen, los datos que faltan (medidas, ubicación, plazo, presupuesto, fotos o planos y alcance del trabajo) y si está lista para cotizar, le faltan datos o no describe una obra concreta. Si la IA responde algo que no está en las listas, no se guarda nada. Lo que se puede comprobar con código no se deja a la IA: si el texto trae una medida, el programa quita "medidas" de los faltantes. El resultado queda en la ficha como una sugerencia, con el modelo y la hora, y no cambia el estado ni el responsable.'))
# ---- 5. recomendaciones ----
sig = f('Para futuras investigaciones:'); bal = f('• Guardar cada semana la última huella') if any(T_(e).startswith('• Guardar') for e in todos()) else f('Guardar cada semana la última huella')
antes(nuevo(bal, '• Sumar al sistema, en este orden, el registro de las solicitudes que llegan por WhatsApp o teléfono (RQ-03), la eliminación de datos al cumplirse el plazo (RQ-19), una revisión automática del borrador antes de que llegue a la gerencia y una memoria con los motivos por los que se devuelven los borradores, para que el asistente no repita el mismo error.'))
# ---- 6. coherencia ----
cambia(f('La primera parte (Figura 5)'), 'designa a un único responsable y le envía una alerta con un enlace a esa ficha.', 'y avisa al equipo con un enlace a esa ficha. Quien pulsa "Tomar" queda como único responsable, y la gerencia puede asignarla o reasignarla.')
cambia(f('La primera parte (Figura 5)'), 'crea o actualiza la ficha del cliente en la bóveda, y avisa', 'crea o actualiza la ficha del cliente en la bóveda y avisa')
cambia(f('Formulario web con consentimiento y aviso'), '(RQ-18, RQ-26, RQ-31)', '(RQ-01, RQ-18, RQ-26, RQ-31)')
cambia(f('• Trabajo de campo para la línea base'), 'Trabajo de campo para la línea base:', 'Trabajo de campo para la línea base, que todavía no se hace:')
cambia(f('Nota. Elaboración propia con la matriz de riesgos'), 'y la forma de medir se acordó con la tutora.', 'y ya se definió cómo medir, con un cambio a casos de prueba que falta confirmar con la tutora.')
for t in d.tables:
    for r in t.rows:
        p = r._tr.get_or_add_trPr()
        if p.find(qn('w:cantSplit')) is None: p.insert(0, docx.oxml.OxmlElement('w:cantSplit'))
d.save(SAL); print('guardado')
