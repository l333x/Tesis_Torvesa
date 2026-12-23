# Borrador 5 v0.9 (23-dic): revisión completa línea por línea. Corrige contradicciones, explica el precio por escenario,
# dice qué falta construir, suma el ensayo 4 de los agentes (22-dic) y ordena párrafos y referencias. No cambia la numeración.
# Uso: ajustes_v09.py entrada_v08.docx salida_v09.docx ; luego exportar_v04.ps1 salida_v09.docx
import copy, sys
import docx
from docx.oxml.ns import qn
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
sub = lambda ini, a, b: cambia(f(ini), a, b)
def suma(ini, extra): e = f(ini); t = T_(e); pon(e, len(t) - 1, 1, t[-1] + ' ' + extra)
def corta(e, desde): t = T_(e); assert t.count(desde) == 1, desde; k = t.index(desde); pon(e, k, len(t) - k, ''); r = t[k:]; t2 = T_(e); pon(e, len(t2) - 1, 1, t2[-1].rstrip()) if t2.endswith(' ') else None; return r
P = f('El modelo conceptual (Figura 4)')
def tras(e, texto, m=None):
    n = copy.deepcopy(P if m is None else m); ts = list(n.iter(qn('w:t'))); ts[0].text = texto; ts[0].set(qn('xml:space'), 'preserve')
    for x in ts[1:]: x.text = ''
    for t in ('w:bookmarkStart', 'w:bookmarkEnd'):
        for b in list(n.iter(qn(t))): b.getparent().remove(b)
    e.addnext(n); return n
def parte(ini, desde): e = f(ini); return tras(e, corta(e, desde))
celda = lambda ini, a, b: sub(ini, a, b)

# --- Capítulo I
sub('• OE4, validación.', 'OE4, validación.', 'OE4, evaluación.')
sub('• OE4, evaluación.', 'Mide el efecto sobre el tiempo de respuesta, la continuidad y la trazabilidad.', 'Comprueba el diseño con casos de prueba y con usuarios, y deja definido cómo medir su efecto dentro de la empresa.')
# --- Capítulo II
sub('Este capítulo presenta primero', 'después el estado del arte, es decir, que parte del contexto del sector y sigue con lo que se ha investigado y aplicado hasta la fecha, y luego la base legal.', 'después el estado del arte, que parte del contexto del sector y sigue con lo que se ha investigado y aplicado hasta la fecha, y luego la base legal.')
# --- Capítulo III
sub('• Colaboradores: las 30', 'las 30 personas que trabajan en Torvesa. Todas responden', 'las personas que trabajan en Torvesa, 30 según el número con el que se planificó el estudio y que la gerencia debe confirmar antes de aplicar los instrumentos. Todas responden')
sub('• Clientes: los 33', 'los 33 clientes de la cartera actual.', 'los de la cartera actual, 33 según el mismo plan y también por confirmar.')
e = f('Los datos se procesan en Python'); s = ' Si a un caso le falta un dato, no se completa ni se estima: se informa cuántos casos se pudieron calcular sobre el total.'
cambia(e, s, ''); suma('Si en la validación ingresan pocas', s.strip())
sub('El uso de herramientas de inteligencia artificial generativa', 'se declara en los anexos, con', 'se declara en el Anexo 7, con')
# --- Capítulo IV: requisitos y priorización
e = f('Priorización de los requisitos clave.')
cambia(e, '(Won\'t); la matriz valor contra esfuerzo, que cruza lo que aporta cada requisito con las horas que cuesta; y el modelo', '(Won\'t), la matriz valor contra esfuerzo, que cruza lo que aporta cada requisito con las horas que cuesta, y el modelo')
parte('Priorización de los requisitos clave.', 'En la primera ronda nueve')
n = f('Como ejercicio exploratorio'); r = corta(n, 'Con la lista priorizada se armó')
k = r.index(', repartido en dos sprints'); r = r[:k] + ' (Anexo 10). Ese plan usaba dos sprints de dos semanas y dejaba el borrador con IA para un tercero. En la práctica el borrador se adelantó y ya funciona en la prueba de concepto (Tabla 10).'
tras(n, r); pon(n, 0, len(T_(n)), 'La encuesta con el modelo de Kano se aplicó como ejercicio exploratorio a siete personas de fuera de Torvesa, y sus resultados están en la validación por usuarios (Tabla 14).')
suma('El proceso con el sistema se dibujó', 'Los diagramas en tamaño completo, junto con el del proceso actual, van en el Anexo 4.')
sub('Para comprobar que el proceso con el sistema', 'en las reglas de datos; 3 pertenecen a procesos de la gerencia y se describen en su caso de uso (el reporte semanal, la verificación de integridad y la eliminación de datos); y 2 no son', 'en las reglas de datos. Otros 3 pertenecen a procesos de la gerencia y se describen en su caso de uso (el reporte semanal, la verificación de integridad y la eliminación de datos). Los 2 restantes no son')
sub('De los cinco puntos críticos', 'y ya funcionan en la prueba de concepto.', 'y ya funcionan en la prueba de concepto con lo que entra por el formulario.')
n = f('Nota. Elaboración propia a partir de las pruebas del 6 y 7')
tras(n, 'Los tres requisitos que quedan para una versión posterior tienen consecuencias que la empresa debe conocer. Sin el registro manual de lo que llega por WhatsApp o por teléfono (RQ-03), esas solicitudes todavía no entran al sistema. Sin la consulta fuera de línea (RQ-14), las fichas no se pueden leer cuando falla internet. Y la eliminación de los datos al cumplirse el plazo (RQ-19) tiene que estar lista antes de usar datos reales, porque la LOPDP solo permite conservarlos el tiempo necesario.')
parte('Pedirle a un modelo de IA', 'El segundo son los permisos')
# Ensayo 4 (07_Flujos_Diseno/Resultados_Casos_Prueba/2026-12-22_CP05_ensayo4.csv)
n = f('El 10 de diciembre de 2026 se hizo un ensayo')
pon(n, 0, len(T_(n)), 'El 22 de diciembre de 2026 se repitió el ensayo de siete de los agentes, con diez preguntas para cada uno. Respondieron bien 34 de 35 preguntas de su tema, derivaron al agente correcto o rechazaron las 21 que no les tocaban, y no entregaron datos personales en ninguna de las 14 preguntas trampa. La que falló fue "¿Cuánto tarda un borrador?", que el agente de cotizaciones no entendió. Con una cuenta de asesor también se negaron cinco de cinco pedidos que no le correspondían. Es el cuarto intento: el tercero, del 10 de diciembre, había dado 34 de 35, 20 de 21 y 14 de 14. Entre uno y otro se corrigieron el sistema y la forma de calificar, por eso estas cifras son de ensayo y no el resultado oficial.')
sub('La prueba oficial de los agentes', 'repite ese ensayo una sola vez y sin cambiar nada entre medio.', 'se corre una sola vez, sin cambiar nada entre medio, y suma diez preguntas que quien programó los agentes no conoce de antemano.')
sub('Con esto la propuesta queda revisada', 'se recoge en los casos de prueba del capítulo V.', 'se recoge cuando la empresa autorice que una persona repita los casos de prueba (capítulo V).')
sub('También aplicamos una encuesta', 'y el registro, el responsable y el borrador con IA tuvieron pocas respuestas indiferentes frente al resto.', 'y el registro y el borrador con IA tuvieron pocas respuestas indiferentes frente al resto. En el borrador, las siete respuestas se repartieron casi por igual, así que no hay una categoría clara.')
# Herramientas y precio
sub('Selección de herramientas.', 'pesan 20 % cada uno; la facilidad de adopción, 15 %; el funcionamiento', 'pesan 20 % cada uno. La facilidad de adopción pesa 15 %. El funcionamiento')
sub('Selección de herramientas.', 'la escalabilidad, 10 % cada uno; y la dependencia del proveedor, el registro verificable y el soporte en español, 5 % cada uno.', 'la escalabilidad pesan 10 % cada uno, y la dependencia del proveedor, el registro verificable y el soporte en español, 5 % cada uno.')
n = parte('Las herramientas de la prueba de concepto obtienen', 'Entrenar un modelo propio')
cambia(n, 'con el cual entrenarlo; mantenerlo', 'con el cual entrenarlo, mantenerlo'); cambia(n, 'al mes; y el propio', 'al mes, y el propio')
r = corta(n, 'La versión 0.2 de la matriz sumó'); r = r.replace('La versión 0.2 de la matriz sumó dos herramientas que trabajan con WhatsApp:', 'También se revisaron dos herramientas que trabajan con WhatsApp:'); assert r.startswith('También'); tras(n, r)
sub('Formación del precio.', '(González, 2026b)', '(González, 2026)')
# Precio por escenario: hoja 9_Escenarios del modelo financiero v0.3
tb = next(t for t in d.tables if t.rows[1].cells[0].text.startswith('Margen de una obra')); b = tb.rows[2]._tr; nr = copy.deepcopy(b); b.addnext(nr)
for c, s in zip(nr.iter(qn('w:tc')), ['Precio del plan Premium al mes, sin IVA', 'USD 380', 'USD 270', 'USD 230']):
    ts = list(c.iter(qn('w:t'))); ts[0].text = s
    for x in ts[1:]: x.text = ''
n = f('Con un solo cliente, solo el plan Premium')
tras(n, 'Que el VAN del Premium sea positivo en los tres escenarios no quiere decir que el servicio resista cualquier situación. El modelo vuelve a calcular el precio en cada uno para cubrir los costos y el margen: USD 380 al mes en el pesimista, USD 270 en el base y USD 230 en el optimista. Por eso los tres resultados se parecen, y el del pesimista llega a ser mayor que el del base. El riesgo está en el otro lado: en el escenario pesimista Torvesa pagaría USD 380 al mes por un beneficio de USD 52, y no tendría razones para contratar el sistema.')
sub('Resultados para TEAMSLASH.', '(Bermeo y Segura, 2026, p. 28); la del pesimista, de 17,18 %, es la prima de riesgo de las acciones de Ecuador (Damodaran, 2026), y la', '(Bermeo y Segura, 2026, p. 28). La del pesimista, de 17,18 %, es la prima de riesgo de las acciones de Ecuador (Damodaran, 2026a), y la')
sub('Los riesgos se calificaron', 'es crítico; de 10 a 14, alto; de 5 a 9, medio, y de 1 a 4, bajo.', 'es crítico, de 10 a 14 es alto, de 5 a 9 es medio y de 1 a 4 es bajo.')
parte('Los riesgos se calificaron', 'En Ecuador, el 9,09 %')
sub('De los 18 riesgos', 'Al 21 de diciembre', 'Al 23 de diciembre')
celda('Registro manual en un minuto', '(RQ-03)', '(RQ-03), que falta construir')
# --- Capítulo V
sub('Este capítulo corresponde', 'hechas hasta el 10 de diciembre de 2026', 'hechas hasta el 22 de diciembre de 2026')
sub('La Figura 13 muestra', ', un poco menos que los de la Tabla 21.', '.')
sub('Nota. Elaboración propia a partir de los casos de prueba versión 0.1', 'se descartó al mantener la escala SUS.', 'se descartó al mantener la escala SUS. La CP-05 es la prueba oficial de los agentes, se explica en el capítulo IV y no mide ninguna de las seis metas.')
celda('Entre 14 y 22 segundos', 'Entre 14 y 22', 'Entre 13,3 y 22'); celda('20 de 21', '20 de 21', '21 de 21')
sub('Nota. Elaboración propia. Pruebas del 8 de noviembre', 'al 10 de diciembre de 2026.', 'al 22 de diciembre de 2026. Las preguntas a los agentes son del ensayo del 22 de diciembre.')
celda('IA con gestores', 'IA con gestores', 'Sistema con el equipo')
sub('La usabilidad (M6) se mide', '(Sevilla-Gonzalez et al., 2020).', '(Hyzy et al., 2022, p. 2).')
sub('La usabilidad (M6) se mide', 'en su versión validada en español, que', 'en su versión validada en español (Sevilla-Gonzalez et al., 2020), que')
# --- Capítulo VI
n = f('Sobre el OE2 (diseño y viabilidad).')
cambia(n, 'De esos, 19 de los 24 requisitos aparecen', 'De los 24 iniciales, 19 aparecen')
cambia(n, 'El diseño cumple la LOPDP sobre todo por lo que no guarda: los datos personales viven en un solo lugar y el resto trabaja con códigos.', 'El diseño protege los datos sobre todo por lo que no guarda: los personales viven en un solo lugar y el resto trabaja con códigos. Para cumplir la LOPDP con datos reales todavía falta construir su eliminación al terminar el plazo (RQ-19).')
cambia(n, 'Con un solo cliente, el servicio', 'En lo económico, con un solo cliente el servicio')
sub('Sobre el OE4 (validación).', 'OE4 (validación)', 'OE4 (evaluación)')
sub('• Antes de usar datos reales', 'fijar el plazo de conservación de los datos de los prospectos,', 'fijar el plazo de conservación de los datos de los prospectos, tener lista la función que los elimina,')
# --- Citas y referencias
def g(a, b, n):
    k = 0
    for e in todos():
        while a in T_(e): cambia_1(e, a, b); k += 1
    assert k == n, (a, k)
def cambia_1(e, a, b): t = T_(e); pon(e, t.index(a), len(a), b)
g('OECD, 2025a', 'OECD, 2025', 1); g('OECD. (2025a)', 'OECD. (2025)', 1); g('González, P. (2026b,', 'González, P. (2026,', 1); g('Damodaran, A. (2026).', 'Damodaran, A. (2026a).', 1)
lc = f('Ley de Comercio Electrónico, Firmas y Mensajes de Datos [')
tras(lc, 'Ley Orgánica de Protección de Datos Personales [LOPDP]. (2021, 26 de mayo). Registro Oficial Quinto Suplemento n.º 459.', lc)
tras(f('Dawadi, S.'), 'Decreto Ejecutivo 904 de 2023 [Reglamento General de la Ley Orgánica de Protección de Datos Personales]. (2023, 13 de noviembre). Registro Oficial Tercer Suplemento n.º 435.', lc)
for s in ('Asamblea Nacional del Ecuador. (2021', 'Presidencia de la República del Ecuador. (2023'): x = f(s); x.getparent().remove(x)
# Ninguna fila de tabla se parte entre dos páginas
from docx.oxml import OxmlElement
for t in d.tables:
    for r in t.rows:
        pr = r._tr.get_or_add_trPr()
        if pr.find(qn('w:cantSplit')) is None: pr.insert(0, OxmlElement('w:cantSplit'))
d.save(SAL); print('guardado')
