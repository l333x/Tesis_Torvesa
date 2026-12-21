# Borrador 5 v0.5 (21-dic): la tesis deja de dar por hecha la validación de dos semanas en Torvesa.
# Opción B: casos de prueba + prueba de uso con 6 a 8 personas (23-28 dic) + protocolo listo de la validación
# en la empresa (M1 y M3 quedan para cuando Torvesa autorice). También: «servidor propio» -> servidor en la nube
# (Railway), riesgo de Railway materializado, OE5 con el manual de uso. Parte de la v0.4, que no se toca.
# Uso: ajustes_v05.py entrada_v04.docx salida_v05.docx ; luego exportar_v04.ps1 salida_v05.docx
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

PU = 'una prueba de uso con seis a ocho personas'

# portada
sub('BORRADOR 5 PARA REVISIÓN', '18 de diciembre de 2026', '21 de diciembre de 2026')

# resumen y abstract
sub('Este trabajo diseña un sistema', 'La propuesta se evalúa con tres casos de prueba, la opinión de usuarios y una validación del diseño en operación experimental controlada de dos semanas, frente a seis metas.',
    'La propuesta se evalúa frente a seis metas con tres casos de prueba, la opinión de usuarios y ' + PU + '; la validación del diseño en operación experimental controlada dentro de la empresa queda con su protocolo listo.')
sub('This work designs an automation', 'The proposal is evaluated with three test cases, the opinion of users and a two-week validation of the design in controlled experimental operation, against six goals.',
    'The proposal is evaluated against six goals with three test cases, the opinion of users and a usability test with six to eight people; the validation of the design in controlled experimental operation within the company is left with its protocol ready.')

# capítulo I
sub('Se espera que el primer contacto', 'Las pruebas de dos semanas darán una primera evidencia',
    'Los casos de prueba y la prueba de uso darán una primera evidencia')
sub('Diseñar un sistema de automatización para la gestión comercial de la Constructora Torvesa, que integre',
    'y validarlo mediante una validación del diseño en operación experimental controlada de dos semanas que mida su efecto sobre',
    'evaluarlo en condiciones controladas y dejar listo el protocolo para medir en la empresa su efecto sobre')
sub('• OE4.', 'Validar el diseño del sistema mediante tres casos de prueba y una validación del diseño en operación experimental controlada de dos semanas, midiendo los indicadores definidos frente a la línea base.',
    'Evaluar el diseño del sistema mediante tres casos de prueba y ' + PU + ', y dejar listo el protocolo de la validación del diseño en operación experimental controlada dentro de la empresa.')
sub('• Dónde y cuándo:', 'con pruebas de dos semanas en diciembre de 2026', 'con casos de prueba y una prueba de uso en diciembre de 2026')
sub('• Limitaciones: es un solo caso', 'En dos semanas pueden entrar pocas solicitudes, y en ese caso los resultados se leen como descriptivos.',
    'Las pruebas usan datos ficticios y personas que no son de Torvesa, así que miden el diseño y no su efecto en la empresa; ese efecto queda para la validación dentro de Torvesa.')
sub('El estudio se centra en tres procesos', 'un servidor propio', 'un servidor en la nube (Railway)')
sub('En el proyecto integrador desarrollamos TEAMSLASH', 'en un servidor propio', 'en un servidor en la nube')

# capítulo III
sub('Es una investigación aplicada', 'y lo somete a prueba en la organización mediante tres casos de prueba y una validación del diseño en operación experimental controlada de dos semanas.',
    'y lo evalúa con tres casos de prueba en condiciones controladas y ' + PU + '.')
sub('Es una investigación aplicada', 'con una comparación antes y después en un solo grupo, en la validación.',
    'con una comparación con y sin el sistema, en los casos de prueba.')
sub('• Evaluación: validación', 'validación del diseño en operación experimental controlada durante dos semanas y comparación con la línea base (capítulo V).',
    'casos de prueba con y sin el sistema, prueba de uso y protocolo de la validación dentro de la empresa (capítulo V).')
sub('La unidad de análisis operativa', 'para la evaluación, todas las solicitudes que ingresen durante la validación del diseño en operación experimental controlada.',
    'para la validación dentro de la empresa, cuando se haga, todas las solicitudes que ingresen en ese período.')
sub('• Casos de prueba y capacitación del equipo', 'Casos de prueba y capacitación del equipo (diciembre de 2026).',
    'Casos de prueba y prueba de uso con seis a ocho personas (22 al 28 de diciembre de 2026).')
sub('• Validación del diseño en operación experimental controlada (dos semanas',
    'Validación del diseño en operación experimental controlada (dos semanas, en diciembre de 2026), según su protocolo:',
    'Protocolo de la validación del diseño en operación experimental controlada dentro de la empresa, de dos semanas, que se ejecuta cuando Torvesa la autorice:')
sub('• Medición posterior', 'Medición posterior, análisis antes y después y redacción de resultados (diciembre de 2026).',
    'Análisis de resultados y redacción (28 de diciembre de 2026 al 3 de enero de 2027).')

# capítulo IV, riesgos
sub('De los 18 riesgos identificados', 'que no depende del equipo y es la ruta crítica del proyecto.',
    'que no depende del equipo y es la ruta crítica del proyecto. Al 21 de diciembre de 2026 no hay constancia de esa autorización; por eso la validación dentro de la empresa queda como protocolo (capítulo V).')
sub('Nota. Elaboración propia con la matriz de riesgos versión 0.1', 'Las calificaciones sin dato son una valoración del equipo.',
    'Las calificaciones sin dato son una valoración del equipo. Un riesgo técnico se materializó después: el servidor en la nube (Railway) dejó de responder el 10 de diciembre de 2026 y el formulario no guarda solicitudes hasta que se recupere.')

# capítulo V
sub('Este capítulo corresponde a las actividades de demostración',
    'la validación del diseño en operación experimental controlada con las solicitudes reales de la empresa (M1 y M3) y la evaluación de la usabilidad (M6).',
    PU + ' de fuera de Torvesa, que mide la usabilidad (M6), y el protocolo de la validación dentro de la empresa, que medirá M1 y M3 cuando Torvesa la autorice.')
sub('Este capítulo corresponde a las actividades de demostración',
    'La medición dentro de la empresa se hace en la segunda quincena de diciembre de 2026, con la autorización de Torvesa.',
    'Los casos de prueba y la prueba de uso se hacen entre el 22 y el 28 de diciembre de 2026.')
sub('Se diseñaron tres casos de prueba', 'Los casos se ejecutan en diciembre de 2026.',
    'Los casos se ejecutan entre el 22 y el 28 de diciembre de 2026; al 21 de diciembre ninguno se ha corrido y sus resultados entran en la versión final.')
sub('La validación dura dos semanas', 'La validación dura dos semanas, en diciembre de 2026, con el equipo comercial de Torvesa y todas las solicitudes reales que ingresen en ese período.',
    'La validación dentro de Torvesa no alcanza a hacerse antes de la entrega: no hay constancia de la autorización de la empresa y el servidor de la prueba de concepto no responde desde el 10 de diciembre de 2026. Queda diseñada para dos semanas, con el equipo comercial y todas las solicitudes reales que ingresen en ese período.')
sub('La usabilidad (M6) se mide', 'que responden los colaboradores de Torvesa que usan el sistema.',
    'que responden las seis a ocho personas de la prueba de uso, compañeros de la universidad y del trabajo de los autores, después de hacer diez tareas con el sistema y con no más de diez minutos de explicación. Como no son del equipo de Torvesa, el resultado mide la facilidad de uso del diseño y no su adopción en la empresa.')
sub('Tercero, el análisis económico', 'La validación de dos semanas no alcanza para medir obras recuperadas',
    'Ni siquiera una validación de dos semanas en la empresa alcanzaría para medir obras recuperadas')
sub('Las limitaciones son las declaradas', 'pocas solicitudes en dos semanas', 'pruebas con datos ficticios y con personas de fuera de la empresa')

# capítulo VI
sub('Sobre el OE4 (validación).', 'tres casos de prueba con un usuario de la empresa, seis metas y las zonas de tolerancia.',
    'tres casos de prueba, ' + PU + ', seis metas, las zonas de tolerancia y el protocolo de la validación dentro de la empresa.')
sub('Sobre el OE5 (documentación y transferencia).', 'El manual de operación y los lineamientos de uso de la información acompañan la entrega del sistema',
    'Un manual de uso corto explica cómo trabaja el asesor desde Slack y la gerencia desde la página interna, y los lineamientos de uso de la información fijan qué datos nunca llegan a la IA. Los dos acompañan la entrega del sistema')

# tablas
sub('Validar el diseño en operación experimental controlada durante dos semanas', 'Validar el diseño en operación experimental controlada durante dos semanas',
    'Dejar listo el protocolo de la validación del diseño en operación experimental controlada (dos semanas en la empresa)')
sub('RQ-23 Validación de dos semanas', 'Validación de dos semanas', 'Protocolo de la validación')
sub('Herramientas de la prueba de concepto (servidor propio', 'servidor propio', 'servidor en la nube')

d.save(SAL)
resto = [T_(e)[:90] for e in todos() if 'dos semanas' in T_(e) or 'servidor propio' in T_(e)]
print('guardado', SAL); print('quedan con «dos semanas» o «servidor propio»:', *resto, sep='\n  ')
