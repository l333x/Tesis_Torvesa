# Borrador 5 v0.6 (23-dic): coherencia para el tutor privado. No agrega resultados ni fuentes: separa lo hecho de lo
# que depende de Torvesa, responde las preguntas orientadoras y suma el manual de uso a los anexos.
# Uso: ajustes_v06.py entrada_v05.docx salida_v06.docx ; luego exportar_v04.ps1 salida_v06.docx
import copy
import docx, sys
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph

d = docx.Document(sys.argv[1]); SAL = sys.argv[2]
T_ = lambda e: ''.join(x.text or '' for x in e.iter(qn('w:t')))
def todos():  # párrafos del cuerpo y de las tablas, sin el índice
    return [e for e in d.element.body.iter(qn('w:p'))
            if not Paragraph(e, d).style.name.lower().startswith('toc')]
def f(ini):
    L = [e for e in todos() if T_(e).startswith(ini)]
    assert len(L) == 1, ('no está o repetido', ini, len(L))
    return L[0]
def sub(ini, a, b):
    e = f(ini); t = T_(e); assert t.count(a) == 1, (ini, a)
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

def tras(e, texto, m=None):  # párrafo nuevo después de e, con el formato de m
    n = copy.deepcopy(e if m is None else m); ts = list(n.iter(qn('w:t'))); ts[0].text = texto; ts[0].set(qn('xml:space'), 'preserve')
    for x in ts[1:]: x.text = ''
    e.addnext(n); return n

sub('BORRADOR 5 PARA REVISIÓN', 'BORRADOR 5 PARA REVISIÓN DE LA TUTORA · 21 de diciembre de 2026', 'BORRADOR 5 PARA REVISIÓN · 23 de diciembre de 2026')
# cap. I: la carta es del tema; la validación con solicitudes reales necesita otra autorización
sub('El estudio es viable porque', 'porque Torvesa dio su carta de autorización, la plataforma',
    'porque el diseño de titulación aprobado incluye la carta de autorización de Torvesa para el tema, la plataforma')
sub('El estudio es viable porque', 'con un costo bajo durante las pruebas.',
    'con un costo bajo durante las pruebas. El permiso puntual para medir con solicitudes reales es aparte y sigue pendiente (capítulo V).')
# cap. III: lo que se hace en este trabajo y lo que queda en el protocolo
sub('El trabajo adopta un enfoque mixto', 'y resultados de pruebas antes y después de la validación.', 'y resultados de pruebas con y sin el sistema.')
sub('Los dos componentes se integran', 'las cifras antes y después se leen', 'las cifras con y sin el sistema se leen')
sub('• Identificación del problema:', 'levantamiento de la línea base con datos reales de la empresa', 'definición de cómo se levanta la línea base con datos reales de la empresa')
sub('Dentro de la actividad de diseño se usa', 'el prototipo se prueba con el equipo comercial', 'el prototipo se prueba con usuarios')
sub('La lista siguiente resume', 'La lista siguiente resume qué se aplica, a quién y para qué meta.',
    'La lista siguiente resume qué se aplica, a quién y para qué meta. Al 23 de diciembre de 2026 se han hecho las dos entrevistas exploratorias y la encuesta con el modelo de Kano. Los instrumentos que dependen de la empresa (I1 a I4, I6, el cronometraje y la muestra documental) están listos y se aplican cuando Torvesa lo autorice.')
sub('• Escala de usabilidad SUS (I5)', 'solo para quienes usan el sistema durante la validación.', 'para las seis a ocho personas de la prueba de uso.')
sub('• Trabajo de campo para la línea base', 'y prueba de recuperación inicial (diciembre de 2026).', 'y prueba de recuperación inicial (cuando la empresa lo autorice).')
sub('Las variables de evaluación son cinco', 'y se mide igual antes y después, con el mismo procedimiento y durante un período de la misma duración.',
    'y se mide con el mismo procedimiento en las dos condiciones que se comparan: con y sin el sistema en los casos de prueba, y antes y después en la validación dentro de la empresa.')
sub('Los datos se procesan en Python', 'Para comparar el antes y el después se aplican pruebas',
    'En los casos de prueba hay pocas mediciones, así que se informan medianas, mínimos y máximos. Para comparar el antes y el después en la validación dentro de la empresa, el protocolo prevé pruebas')
sub('• Wilcoxon', '(SUS y prueba de recuperación)', '(prueba de recuperación)')
# cap. IV y V
sub('La línea base de M1 y M3 se calcula', 'sin datos de clientes.', 'sin datos de clientes. Al 23 de diciembre de 2026 esos datos no se han recibido, por lo que M1 y M3 todavía no tienen línea base medida.')
sub('Para compensar el primero', 'Una persona de Torvesa que atiende clientes repite', 'Si la empresa lo autoriza, una persona de Torvesa que atiende clientes repite')
# cap. VI
sub('Sobre el OE1 (diagnóstico).', 'confirman que el problema no es solo de Torvesa.',
    'apuntan a que el problema no es solo de Torvesa. La línea base de los tiempos y de la fuga queda pendiente, porque necesita las fechas de las solicitudes de la empresa; por eso este objetivo se cumple en parte.')
e = f('Sobre el OE5 (documentación y transferencia).')
R = ['Las cuatro preguntas orientadoras se responden así:',
 'Sobre la PO1, los pasos que provocan demoras y pérdida de información son cinco: la espera del mensaje, la asignación informal, la cotización que empieza de cero, el seguimiento de memoria y el historial guardado en los celulares.',
 'Sobre la PO2, la información mínima es el código del cliente, sus solicitudes con estado, responsable y horas, las cotizaciones anteriores y una plantilla por tipo de obra sin precios.',
 'Sobre la PO3, las reglas son un responsable único por solicitud, un recordatorio a los 15 minutos con aviso a la gerencia, una fecha de seguimiento y un motivo obligatorio al cerrar un cliente perdido.',
 'Sobre la PO4, el historial se protege con un registro de solo agregar, en el que cada evento lleva su huella y la del anterior. Ahí se guardan solo huellas y códigos, y los datos personales quedan en una carpeta aparte que la IA no lee.']
m = f('Las conclusiones se organizan por objetivo específico.')
for t in R: e = tras(e, t, m)
e = f('Anexo 12. Índice de figuras.'); tras(e, 'Anexo 13. Manual de uso del sistema y lineamientos de uso de la información.')
sub('Sobre el OE5 (documentación y transferencia).', 'Los dos acompañan la entrega del sistema', 'Los dos acompañan la entrega del sistema (Anexo 13)')
d.save(SAL); print('guardado', SAL)
