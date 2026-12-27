# Borrador 5 v0.13 (27-dic): por qué la tasa es 15 % (con dos tesis de Quito), fórmula del punto de equilibrio, estado al 27-dic,
# autorización de Torvesa dicha sin contradicción, 30 y 33 por confirmar también en el capítulo I, y puntos y coma.
# Uso: ajustes_v13.py entrada_v12.docx salida_v13.docx modelo.xlsx ; luego exportar_v04.ps1 salida_v13.docx
import copy, re, sys
import docx, openpyxl
from docx.oxml.ns import qn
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
    n = copy.deepcopy(m); ts = list(n.iter(qn('w:t'))); ts[0].text = texto; ts[0].set(qn('xml:space'), 'preserve')
    for x in ts[1:]: x.text = ''
    for t in ('w:bookmarkStart', 'w:bookmarkEnd'):
        for b in list(n.iter(qn(t))): b.getparent().remove(b)
    return n
w = openpyxl.load_workbook(sys.argv[3], data_only=True)
F = [c for r in w['6_Flujo_Caja'].iter_rows(values_only=True) if r[0] == 'F5' for c in r if isinstance(c, (int, float))]
npv = lambda r: sum(x / (1 + r) ** t for t, x in enumerate(F))
assert abs(npv(.15) - 379.825) < .01; v17 = npv(.1718); pe = 186.514 / (1 - 36.743 / 270); print('VAN al 17,18 %', v17, 'PE', pe); assert 215 < pe < 217
# ---- 1. la tasa de descuento ----
m = f('Que el VAN del Premium')
f('Resultados para TEAMSLASH.').addnext(nuevo(m, 'La tasa de 15 % está dentro de esas dos referencias y es parecida a la de otros estudios de factibilidad hechos en Quito: Ramírez Tacurí (2021, p. 111) llega a 15,75 % sumando el costo de los recursos propios, el del préstamo, el riesgo país y la inflación, y Tapia García (2019, p. 119) usa 13,84 % para una empresa de soluciones tecnológicas. La decisión no depende de haber elegido 15 %, porque con la tasa más alta, de 17,18 %, y el mismo precio, el VAN del Premium baja de USD 380 a USD %d y sigue siendo positivo.'.replace('%d', str(round(v17)))))
r = f('Tapia, E. (2024'); n = nuevo(r, 'Tapia García, M. J. (2019). Plan de negocios para la creación de una empresa de soluciones tecnológicas [Trabajo de titulación, Pontificia Universidad Católica del Ecuador]. Repositorio PUCE. https://repositorio.puce.edu.ec/handle/123456789/15621'); r.addnext(n)
cambia(f('Costos fijos, variables y punto'), 'así que el punto de equilibrio está en unos USD 216 de ingresos al mes,', 'así que el punto de equilibrio, que se calcula como 186,51 ÷ (1 − 36,74 ÷ 270), está en unos USD 216 de ingresos al mes,')
# ---- 2. estado al 27 de diciembre ----
cambia(f('BORRADOR 5 PARA REVISIÓN'), '23 de diciembre', '27 de diciembre')
cambia(f('La lista siguiente resume'), 'Al 23 de diciembre', 'Al 27 de diciembre')
cambia(f('La línea base de M1 y M3'), 'Al 23 de diciembre', 'Al 27 de diciembre')
cambia(f('Se diseñaron tres casos'), 'Al 23 de diciembre ninguno se ha corrido y sus resultados entran en la versión final.', 'Al 27 de diciembre están en curso y ninguno está cerrado, así que sus resultados entran en la versión final.')
cambia(f('Evidencia al 23 de diciembre'), '23 de', '27 de')
# ---- 3. autorización ----
cambia(f('De los 18 riesgos'), 'Al 23 de diciembre de 2026 no hay constancia de esa autorización.', 'El diseño aprobado incluye la carta de la empresa para encuestas, entrevistas y pruebas, pero al 27 de diciembre falta acordar la fecha y recibir los datos.')
cambia(f('La validación dentro de Torvesa'), 'no hay constancia de la autorización de la empresa y el servidor', 'falta acordar la fecha con la empresa y recibir los datos de sus solicitudes, y el servidor')
cambia(f('De los 18 riesgos'), 'queda como protocolo (capítulo V).', 'queda como protocolo.')
# ---- 4. cifras por confirmar ----
cambia(f('La Constructora Torvesa es una sociedad'), 'Trabajan en ella 30 personas entre personal administrativo, comercial y técnico, y su cartera es de 33 clientes,', 'Según las cifras con las que se planificó el estudio, que la gerencia debe confirmar, trabajan en ella 30 personas entre personal administrativo, comercial y técnico, y su cartera es de 33 clientes,')
# ---- 5. puntos y coma ----
cambia(f('• Entrevista semiestructurada (I3)'), '; las entrevistas sirven', ', y las entrevistas sirven')
cambia(f('La tercera parte (Figura 7)'), 'por tiempo o por un hecho: el recordatorio', 'por tiempo o por un hecho. El primero es el recordatorio')
cambia(f('La tercera parte (Figura 7)'), 'si sigue sin atenderse; el recordatorio de seguimiento después de cotizar; y la reasignación', 'si sigue sin atenderse. El segundo es el recordatorio de seguimiento después de cotizar, y el tercero, la reasignación')
cambia(f('Nota. Elaboración propia con el modelo financiero del Anexo 5, versión 0.3'), 'p. 1); el modelo', 'p. 1), y el modelo')
# ---- 6. el modelo pasa a la versión 0.4 (mismas cifras, suma la hoja de sensibilidad) ----
cambia(f('Nota. Elaboración propia con el modelo financiero del Anexo 5, versión 0.3'), 'versión 0.3 (23 de noviembre de 2026)', 'versión 0.4 (27 de diciembre de 2026)')
cambia(f('Anexo 5. Hojas de cálculo'), 'modelo financiero versión 0.3', 'modelo financiero versión 0.4')
cambia(f('Anexo 5. Hojas de cálculo'), 'relación beneficio/costo y escenarios)', 'relación beneficio/costo, escenarios y sensibilidad)')
# ---- 7. forma: tablas cortas en una sola página y encabezado de la Tabla 24 ----
from docx.shared import Twips
for t in d.tables:
    R = t.rows
    if len(R) <= 9:
        for r in list(R)[:-1]:
            for c in r._tr.iter(qn('w:p')): Paragraph(c, t).paragraph_format.keep_with_next = True
cambia(next(e for e in todos() if T_(e) == 'Nivel después'), 'después', 'final')
d.save(SAL); print('guardado')
