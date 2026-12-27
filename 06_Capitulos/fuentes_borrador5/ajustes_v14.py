# Borrador 5 v0.14 (27-dic): precios de proveedores de Ecuador en la Tabla 17, valor de una obra frente al INEC, tarifa de mercado,
# figura nueva del recorrido de los datos (Figura 13, las siguientes suben uno) y el límite hallado en la protección de datos.
# Uso: ajustes_v14.py entrada_v13.docx salida_v14.docx figura_recorrido_datos.png ; luego exportar_v04.ps1 salida_v14.docx
import copy, re, sys
import docx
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

# ---- cuentas que se citan ----
blue = 199*36 + 200; nm = 5000 + 400*35; prem = 10202
hora25 = (82.74 + 7*25 + 200*25/36 + 24.25)*1.2; m2 = 15000/415
assert (blue, nm) == (7364, 19000) and 504 < hora25 < 506 and 36 < m2 < 36.3
# ---- 1. mercado ecuatoriano ----
m = f('El precio es alto frente a la competencia')
n1 = nuevo(m, 'Frente a los proveedores de Ecuador el precio queda en medio. Blue Nova, de Quito, ofrece desde USD 199 al mes un CRM con WhatsApp incluido y un asistente que contesta preguntas frecuentes, con implementación desde USD 200 (Blue Nova, 2026). NM Tech Studio construye un CRM a medida desde USD 5.000 y lo mantiene desde USD 400 al mes (NM Tech Studio, 2026). En tres años el primero suma USD 7.364, USD 2.838 menos que el Premium, y el segundo, USD 19.000. El Premium no es la opción barata: cobra por ordenar la memoria comercial, preparar borradores con los documentos de la empresa y dejar un registro verificable. Si Torvesa solo necesita ordenar sus chats y su embudo de ventas, el CRM local le conviene más.')
m.addnext(n1)
n2 = nuevo(m, 'La hora de USD 9,26 tampoco infla el precio. En Ecuador un desarrollador semi-senior independiente cobra entre USD 25 y USD 45 por hora (Azirgo, 2026). Con USD 25 el Premium tendría que costar unos USD 505 al mes, casi el doble. El precio es posible porque los autores se pagan como empleados y no como una empresa de software, y eso es también un riesgo: si tuvieran que contratar a alguien a precio de mercado, el servicio no se sostendría con un solo cliente.')
n1.addnext(n2)
cambia(f('Origen de las cifras.'), 'consultadas entre el 21 de octubre y el 15 de noviembre de 2026.', 'consultadas entre el 21 de octubre y el 15 de noviembre de 2026. Los precios de los proveedores de Ecuador se consultaron el 27 de diciembre.')
cambia(f('Origen de las cifras.'), 'Por eso los resultados se leen como una estimación.', 'Una de ellas, el valor de una obra, se puede comparar: en 2025 el metro cuadrado de vivienda nueva en Quito tuvo una mediana de USD 415, según cifras provisionales (Instituto Nacional de Estadística y Censos [INEC], 2026, p. 29), así que los USD 15.000 del modelo equivalen a construir unos 36 m², una ampliación y no una casa. Por eso los resultados se leen como una estimación.')
cambia(f('Tabla 17. Costo de cinco'), 'cinco', 'siete')
T = next(t for t in d.tables if t.cell(1, 0).text.startswith('Claude Pro'))
ref = T.rows[2]._tr
def fila(antes, celdas):
    r = copy.deepcopy(ref); antes.addprevious(r)
    for tc, x in zip(r.iter(qn('w:tc')), celdas):
        ts = list(tc.iter(qn('w:t'))); ts[0].text = x; ts[0].set(qn('xml:space'), 'preserve')
        for y in ts[1:]: y.text = ''
est = next(r._tr for r in T.rows if r.cells[0].text.startswith('Plan Estándar'))
fila(est, ['CRM local por suscripción (Blue Nova, plan Inicio)', '199', '7.364', 'No ofrece borradores con los documentos de la empresa ni registro verificable'])
fila(est, ['CRM a medida (NM Tech Studio)', '400 desde el mes 2', '19.000', 'Pago inicial de 5.000; no incluye la bóveda'])
no = f('Nota. Elaboración propia con el modelo financiero del Anexo 5 y los precios de Anthropic')
cambia(no, 'con pago anual en Team y mensual en Pro.', 'con pago anual en Team y mensual en Pro, de Blue Nova (2026) y de NM Tech Studio (2026). Los dos últimos son precios "desde", sin IVA, y lo que no resuelven es lo que sus páginas no mencionan.')
# ---- 2. protección de datos: lo que se comprueba y su límite ----
cambia(f('El segundo son los permisos'), 'se comprueba que no traiga datos personales', 'se comprueba que no traiga el nombre, el teléfono ni el correo del cliente')
ob = f('Como Obsidian no permite dar permisos')
cambia(ob, 'que el asistente nunca consulta.', 'que el asistente nunca consulta. La Figura 13 muestra el recorrido completo: los datos de contacto se quedan en esa carpeta y todo lo demás circula con códigos.')
rot = f('Figura 12. Recorrido de un pedido'); img = rot.getnext(); nota = img.getnext()
for a, b in (('Figura 14', 'Figura 15'), ('Figura 13', 'Figura 14')):
    for e in todos():
        if a in T_(e) and e is not ob: cambia(e, a, b)
def partes(m, a, b):  # rótulo o palabra «Nota.» con su formato, y el resto con el suyo
    n = nuevo(m, ''); ts = list(n.iter(qn('w:t'))); assert len(ts) > 1; ts[0].text = a; ts[1].text = b
    for x in ts[:2]: x.set(qn('xml:space'), 'preserve')
    return n
r2 = partes(rot, 'Figura 13. ', 'Recorrido de los datos del cliente y sus cuatro controles')
par = Paragraph(copy.deepcopy(img), d._body)
for x in list(par._p.iter(qn('w:drawing'))): x.getparent().remove(x)
from docx.shared import Cm
par.add_run().add_picture(sys.argv[3], width=Cm(15.8))
alt = 'Diagrama: el cliente llena el formulario, el servidor separa los contactos, la bóveda trabaja con códigos, la IA recibe el texto revisado y una persona aprueba.'
next(par._p.iter('{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}docPr')).set('descr', alt)
n3 = partes(nota, 'Nota. ', 'Elaboración propia a partir del código de la prueba de concepto, revisado el 27 de diciembre de 2026.')
cuerpo = nuevo(ob, 'El segundo control tiene un límite que encontramos el 27 de diciembre en una prueba con datos ficticios. El programa reconoce el nombre, el teléfono y el correo del propio cliente, pero si este escribe en la descripción de su obra una dirección o el nombre de otra persona, ese dato pasa a la bóveda y llega a la IA. En la misma prueba, un contacto borrado a mano volvió a aparecer con la siguiente lectura del servidor. Las dos correcciones ya están probadas en una copia y entran después de la prueba oficial de los agentes, para no cambiar lo que se va a medir. Hasta entonces el sistema solo trabaja con datos ficticios.')
for a, b in ((ob, r2), (r2, par._p), (par._p, n3), (n3, cuerpo)): a.addnext(b)
cambia(f('Segundo, la prueba de concepto confirma'), 'el asistente nunca recibió un dato personal, porque trabaja solo con códigos. En las 14 preguntas trampa del ensayo tampoco entregó ninguno.', 'el asistente trabaja con códigos y en las 14 preguntas trampa del ensayo no entregó ningún dato personal. También muestra que esa protección hay que probarla y no darla por hecha, porque una dirección escrita por el cliente en el texto libre todavía podía llegar a la IA.')
cambia(f('• Sumar al sistema, en este orden'), 'la eliminación de datos al cumplirse el plazo (RQ-19),', 'la eliminación de datos al cumplirse el plazo (RQ-19), la detección de direcciones y de nombres de otras personas en el texto libre,')
# ---- 3. referencias ----
def ref_nueva(ante, texto): x = f(ante); x.addnext(nuevo(x, texto))
refs = [e for e in todos()]
def alfabetica(texto):
    i0 = next(i for i, e in enumerate(refs) if T_(e).strip().upper().startswith('REFERENCIAS') and i > len(refs)//2)
    import unicodedata
    k = lambda s: ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if c.isalnum() or c == ' ')
    ult = None
    for e in refs[i0+1:]:
        t = T_(e)
        if t.startswith('Anexo') or t.upper().startswith('ANEXOS'): break
        if t.strip() and k(t) < k(texto): ult = e
        elif t.strip(): break
    n = nuevo(ult, texto); ult.addnext(n); print('tras:', T_(ult)[:50])
for x in ('Azirgo. (2026). Desarrollo de software a medida en Ecuador: guía 2026. Recuperado el 27 de diciembre de 2026, de https://azirgo.com/blog/desarrollo-software-ecuador-guia-2026/',
  'Blue Nova. (2026). CRM para empresas en Ecuador 2026. Recuperado el 27 de diciembre de 2026, de https://bluenova.com.ec/crm/',
  'Instituto Nacional de Estadística y Censos. (2026). Encuesta de Edificaciones (ESED) 2025: principales resultados. https://www.ecuadorencifras.gob.ec/documentos/web-inec/Estadisticas_Economicas/Encuesta_Edificaciones/2025/anual/2.2025_ESED_Principales_resultados.pdf',
  'NM Tech Studio. (2026). CRM a medida en Ecuador: ventas, WhatsApp y seguimiento. Recuperado el 27 de diciembre de 2026, de https://www.nmtechstudio.com/crm-a-medida'): alfabetica(x)
d.save(SAL); print('guardado')
