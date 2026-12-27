# Borrador 5 v0.15 (27-dic): qué separa a un agente de un flujo, agentes en empresas pequeñas y en la construcción, orden de lo
# desarrollado, instalación en una sola computadora con sus costos y consumo medido de la IA. No mueve tablas ni figuras.
# Uso: ajustes_v15.py entrada_v14.docx salida_v15.docx ; luego exportar_v04.ps1 salida_v15.docx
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


def despues(m, *textos):
    for x in textos: n = nuevo(m, x); m.addnext(n); m = n
    return m
# ---- cuentas que se citan ----
assert round((12*1.2)*36, 2) == 518.40 and round(703*1.0) == 703
# ---- 1. qué es un agente ----
a1 = f('Un agente es un sistema que percibe')
despues(a1, 'No todo programa que usa inteligencia artificial es un agente. Anthropic (2024) separa dos casos. En un flujo, los pasos están escritos en el código y el modelo resuelve una parte de cada uno. En un agente, el modelo decide qué pasos dar y qué herramientas usar. La misma fuente recomienda empezar por lo más simple, porque un agente con más libertad cuesta más y puede acumular errores. Un asistente de conversación, a su vez, contesta lo que se le pregunta, pero no hace por su cuenta una tarea de la empresa.',)
cambia(f('En este trabajo seguimos los dos modelos.'), 'así que lo que presentamos es un prototipo.', 'así que lo que presentamos es un prototipo. Con la distinción de Anthropic (2024), la oficina de agentes de este trabajo es sobre todo un conjunto de flujos: el orden de los pasos lo fija el programa y la IA interviene en tres tareas, que son clasificar, redactar y entender un pedido. La llamamos oficina de agentes porque cada papel tiene su tarea, su memoria y sus permisos, no porque actúe sola.')
# ---- 2. mercado ----
h = f('La transformación digital de la construcción'); cu = f('Dos condiciones frenan al sector')
h2 = nuevo(h, 'Los agentes de IA en las empresas pequeñas')
cu.addnext(h2)
p1 = nuevo(cu, 'En 2026 las empresas grandes de tecnología empezaron a ofrecer agentes a negocios pequeños. Meta amplió su agente Muse con funciones para pequeños negocios, aunque lo ofrece solo en Estados Unidos y Canadá (Meta, 2026). Google llevó el agente de Gemini a los planes Business de Workspace, donde trabaja con el correo, los documentos y el calendario de la empresa (Google Workspace, 2026). OpenAI informa que en una semana de septiembre unos cuatro millones de empleados de empresas de menos de 500 personas usaron sus productos, y que casi uno de cada cinco trabajaba en un negocio de menos de diez (OpenAI, 2026).')
h2.addnext(p1)
despues(p1,
 'En la construcción hay casos parecidos al nuestro. Constructora Las Galias, de Colombia, usa la plataforma de Google para reunir el conocimiento interno de la empresa y apoyar sus procesos de ventas y legales (Google Cloud, 2026). Es el antecedente comercial más cercano a la bóveda, pero lo cuenta el proveedor y no publica cuánto mejoró la empresa, así que sirve como ejemplo y no como prueba.',
 'El uso real todavía es bajo. En Estados Unidos menos del 10 % de las empresas de construcción dijo usar IA, y entre las empresas de menos de 20 empleados fue el 17 %, según una encuesta de la Oficina del Censo que cita Garcia Luna (2026). Esos datos hablan de IA en general y no de agentes, y no encontramos una cifra equivalente para el Ecuador. La necesidad que atiende este trabajo no sale de esa moda sino del diagnóstico del capítulo IV. Frente a los productos generales, el aporte está en tres cosas que ellos no traen armadas: el proceso de una constructora, los borradores sin precios que aprueba la gerencia y un registro que muestra si alguien cambió el historial.')
# ---- 3. orden de lo desarrollado ----
sc = f('El trabajo de diseño y desarrollo se organiza con Scrum')
despues(sc, 'El sistema se construyó por partes y en este orden. Lo primero fue TEAMSLASH, en el proyecto integrador: el formulario, el servidor y los avisos al equipo. El 8 de noviembre de 2026 la prueba de concepto unió ese servidor con la bóveda y con el primer borrador de cotización. Entre el 6 y el 7 de diciembre se sumaron las cuentas con rol y la aprobación de la gerencia, y el 10 de diciembre se presentó la página interna con los agentes. El 27 de diciembre se preparó una copia que corre completa en una sola computadora. Cada parte se probó antes de empezar la siguiente, y lo que falló en las pruebas pasó a la lista de trabajo.')
# ---- 4. instalación en una computadora ----
hv = f('Validación de la propuesta por usuarios'); lim = f('El segundo control tiene un límite')
hi = nuevo(hv, 'Instalación en una sola computadora'); hv.addprevious(hi)
i1 = nuevo(lim, 'Desde el 10 de diciembre de 2026 el servidor en la nube no responde, y con él se detuvo el formulario. Para no depender de un tercero el día de la presentación, el 27 de diciembre preparamos una copia de trabajo que instala todo en un equipo con Windows: el formulario, el servidor, la base de datos, la bóveda y la página de los agentes. Se instala una vez con internet. Después solo lo necesitan las tres tareas con IA. Con la conexión cortada, el formulario, la bóveda y la página de los agentes siguieron funcionando.')
hi.addnext(i1)
despues(i1,
 'La probamos con una solicitud ficticia, desde el formulario hasta la aprobación. La solicitud apareció en la bóveda sin datos de contacto, la gerencia la asignó, el asesor registró la llamada y el borrador estuvo listo en unos nueve segundos. Los intentos de un asesor de abrir la solicitud de otro o de aprobar su propio borrador fueron rechazados. También se guardó todo en un archivo, se abrió en otra carpeta y el registro siguió íntegro. Es una comprobación de funcionamiento y no un resultado de la evaluación.',
 'La instalación tiene un límite claro: el formulario solo se abre en ese mismo equipo. Sirve para demostrar, probar y trabajar dentro de la oficina, pero para recibir clientes de la calle el formulario y el servidor tienen que estar publicados en internet.',
 'En reposo la copia ocupó unos 320 MB de memoria, así que una computadora de oficina que Torvesa ya tenga debería alcanzar para probarla, aunque solo la instalamos en un equipo de 24 GB. Si la compra, una laptop de oficina con 16 GB cuesta entre USD 703 y USD 865 de contado en Quito (IDC Mayoristas, 2026). Un servidor alquilado de 2 GB cuesta USD 12 al mes, más un 20 % por la copia semanal (DigitalOcean, s. f.), unos USD 518 en tres años. Conviene la computadora de la oficina para la bóveda y un servidor pequeño para el formulario, porque así los documentos de la empresa no salen de ella.',
 'También se midió el consumo de la IA. Con los precios de lista del proveedor, revisar una solicitud costó unos USD 0,0003 y preparar un borrador entre USD 0,010 y USD 0,017. En una de las pruebas el consumo se disparó: una revisión usó 556.615 unidades de texto en lugar de unas 1.200. La causa fue que el programa de IA cargaba también las herramientas conectadas a la cuenta de quien lo instaló, como su correo. Además de caro es un riesgo, porque el modelo lee textos escritos por clientes. En la copia de trabajo esas conexiones quedaron apagadas y se agregó un tope de gasto por día.')
cambia(f('Nota. Elaboración propia con la matriz de riesgos versión 0.1'), 'el formulario no guarda solicitudes hasta que se recupere.', 'el formulario publicado no guarda solicitudes hasta que se recupere. La copia que corre en una sola computadora no depende de ese servidor.')
# ---- 5. cierre ----
cambia(f('Sobre el OE3 (prototipo funcional'), 'Al 7 de diciembre de 2026 funcionan 27 de los 32 requisitos.', 'Al 7 de diciembre de 2026 funcionan 27 de los 32 requisitos. Desde el 27 de diciembre hay además una copia de trabajo que recorre ese flujo en una sola computadora, sin el servidor en la nube.')
m = f('• Guardar cada semana la última huella')
despues(m, '• Usar una cuenta de IA de la empresa y sin conexiones a correos ni a otras aplicaciones, con un tope de gasto por día, y guardar cada noche una copia de la bóveda en un disco aparte.')
# ---- 6. referencias ----
x = f('Anthropic. (s. f.). Plans'); x.addnext(nuevo(x, 'Anthropic. (2024, 19 de diciembre). Building effective agents. https://www.anthropic.com/engineering/building-effective-agents'))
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
for x in ('DigitalOcean. (s. f.). Droplet pricing. Recuperado el 27 de diciembre de 2026, de https://www.digitalocean.com/pricing/droplets',
  'Garcia Luna, E. (2026, 29 de mayo). AI adoption in business grows steadily but unevenly. Federal Reserve Bank of Minneapolis. https://www.minneapolisfed.org/article/2026/ai-adoption-in-business-grows-steadily-but-unevenly',
  'Google Cloud. (2026, 22 de abril). Small and midsize businesses jumpstart their AI transformations with Gemini Enterprise. https://cloud.google.com/blog/topics/startups/how-gemini-enterprise-is-helping-smbs-jumpstart-their-ai-transformations',
  'Google Workspace. (2026, 16 de diciembre). Bringing the Gemini agent and new admin controls to Google Workspace Business plans. https://workspaceupdates.googleblog.com/2026/12/bringing-gemini-agent-and-new-admin-controls-to-Google-Workspace-Business-plans.html',
  'IDC Mayoristas. (2026, 14 de diciembre). ¿Cuánto cuesta una laptop en Ecuador en 2026 y cómo elegir la ideal según tu uso? https://www.idcmayoristas.com/blog/cuanto-cuesta-una-laptop-en-ecuador-como-elegir-guia-2026/',
  'Meta. (2026, 29 de septiembre). The future is for everyone: Muse for Small Business. https://about.fb.com/news/2026/09/introducing-muse-small-business/',
  'OpenAI. (2026, 30 de septiembre). Helping small businesses put AI to work. https://openai.com/index/helping-small-businesses-put-ai-to-work/'):
    refs = [e for e in todos()]; alfabetica(x)
d.save(SAL); print('guardado')
