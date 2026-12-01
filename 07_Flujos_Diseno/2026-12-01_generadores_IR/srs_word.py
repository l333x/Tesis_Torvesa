"""SRS v0.2 para personas, en el formato de los deberes de IR (UPS, Times New Roman, tablas APA)."""
import sys
from pathlib import Path
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).parent))
sys.path.insert(0, "F:/Obsidian/Tesis_Torvesa/99_Scripts/gestion")
from datos_srs import R, HU, DEF, SC, MODULOS  # noqa
from estilo_docx import a_pdf  # noqa

D = Path("F:/Obsidian/Tesis_Torvesa/07_Flujos_Diseno")
OUT = D / "2026-12-01_SRS_TEAMSLASH_v0.2.docx"

doc = Document()
for s in doc.sections:
    s.top_margin = s.bottom_margin = Cm(2.5); s.left_margin = s.right_margin = Cm(2.5)
st = doc.styles["Normal"]; st.font.name = "Times New Roman"; st.font.size = Pt(12)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
st.paragraph_format.line_spacing = 1.5; st.paragraph_format.space_after = Pt(6)
for n, tam in [("Heading 1", 12), ("Heading 2", 12)]:
    h = doc.styles[n]; h.font.name = "Times New Roman"; h.font.size = Pt(tam); h.font.bold = True
    h.font.color.rgb = RGBColor(0, 0, 0); rf = h.element.rPr.rFonts
    for a in ('w:asciiTheme', 'w:hAnsiTheme', 'w:eastAsiaTheme', 'w:cstheme'):
        if rf.get(qn(a)) is not None: del rf.attrib[qn(a)]
    for a in ('w:ascii', 'w:hAnsi', 'w:eastAsia', 'w:cs'): rf.set(qn(a), 'Times New Roman')
    h.paragraph_format.space_before = Pt(12); h.paragraph_format.space_after = Pt(6)
doc.styles["Heading 2"].font.italic = False

def p(txt, centrado=False, negrita=False, cursiva=False, tam=None, antes=0, despues=6, sangria=True):
    par = doc.add_paragraph()
    if centrado: par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    else: par.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    par.paragraph_format.space_before = Pt(antes); par.paragraph_format.space_after = Pt(despues)
    r = par.add_run(txt); r.bold = negrita; r.italic = cursiva
    if tam: r.font.size = Pt(tam)
    return par

def vin(items):
    for t in items:
        par = doc.add_paragraph(style="List Bullet"); par.paragraph_format.space_after = Pt(2)
        par.add_run(t)

def borde(celda, lados):
    tcPr = celda._tc.get_or_add_tcPr(); b = OxmlElement("w:tcBorders")
    for lado in ("top", "left", "bottom", "right"):
        e = OxmlElement(f"w:{lado}")
        if lado in lados: e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "8"); e.set(qn("w:color"), "000000")
        else: e.set(qn("w:val"), "nil")
        b.append(e)
    tcPr.append(b)

NT = [0]
def tabla(titulo, cab, filas, anchos, tam=10, nota=None):
    NT[0] += 1
    t1 = doc.add_paragraph(); t1.paragraph_format.space_before = Pt(8); t1.paragraph_format.space_after = Pt(0)
    t1.paragraph_format.keep_with_next = True; t1.add_run(f"Tabla {NT[0]}").bold = True
    t2 = doc.add_paragraph(); t2.paragraph_format.space_after = Pt(4); t2.paragraph_format.keep_with_next = True
    t2.add_run(titulo).italic = True
    tb = doc.add_table(rows=1, cols=len(cab)); tb.alignment = WD_TABLE_ALIGNMENT.CENTER; tb.autofit = False
    for j, c in enumerate(cab):
        cel = tb.rows[0].cells[j]; cel.text = ""; r = cel.paragraphs[0].add_run(c); r.bold = True; r.font.size = Pt(tam)
        borde(cel, ("top", "bottom"))
    for k, f in enumerate(filas):
        row = tb.add_row()
        for j, c in enumerate(f):
            cel = row.cells[j]; cel.text = ""
            partes = c if isinstance(c, list) else [c]
            for i, parte in enumerate(partes):
                par = cel.paragraphs[0] if i == 0 else cel.add_paragraph()
                par.paragraph_format.line_spacing = 1.0; par.paragraph_format.space_after = Pt(2)
                if isinstance(parte, tuple):
                    txt, est = parte
                    r = par.add_run(txt); r.font.size = Pt(tam - (1 if est == "chico" else 0))
                    r.bold = est == "negrita"; r.italic = est == "chico"
                else:
                    r = par.add_run(parte); r.font.size = Pt(tam)
            borde(cel, ("bottom",) if k == len(filas) - 1 else ())
    hdr = tb.rows[0]._tr.get_or_add_trPr(); th = OxmlElement("w:tblHeader"); hdr.append(th)
    for cel in tb.rows[0].cells:
        for par in cel.paragraphs: par.paragraph_format.keep_with_next = True
    for row in tb.rows:
        tr = row._tr.get_or_add_trPr(); cs = OxmlElement("w:cantSplit"); tr.append(cs)
        for j, w in enumerate(anchos): row.cells[j].width = Cm(w)
    if nota:
        n = doc.add_paragraph(); n.paragraph_format.space_before = Pt(3)
        r = n.add_run("Nota. "); r.italic = True; r.font.size = Pt(10)
        n.add_run(nota).font.size = Pt(10)
    doc.add_paragraph().paragraph_format.space_after = Pt(0)

NF = [0]
def figura(ruta, titulo, ancho=15.5, nota=None):
    NF[0] += 1
    t1 = doc.add_paragraph(); t1.paragraph_format.keep_with_next = True; t1.paragraph_format.space_after = Pt(0)
    t1.add_run(f"Figura {NF[0]}").bold = True
    t2 = doc.add_paragraph(); t2.paragraph_format.keep_with_next = True; t2.add_run(titulo).italic = True
    im = doc.add_paragraph(); im.alignment = WD_ALIGN_PARAGRAPH.CENTER; im.paragraph_format.keep_with_next = bool(nota)
    im.add_run().add_picture(str(ruta), width=Cm(ancho))
    if nota:
        n = doc.add_paragraph(); r = n.add_run("Nota. "); r.italic = True; r.font.size = Pt(10); n.add_run(nota).font.size = Pt(10)

def h1(t): doc.add_heading(t, level=1)
def h2(t): doc.add_heading(t, level=2)
def salto(): doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

# ---------------- Portada ----------------
for _ in range(2): p("")
p("UNIVERSIDAD POLITÉCNICA SALESIANA", True, True, despues=0)
p("SEDE QUITO", True, True, despues=0)
p("CARRERA DE NEGOCIOS DIGITALES", True, True)
p("")
p("Asignatura: Ingeniería de Requerimientos, Usabilidad y UX", True)
for _ in range(3): p("")
p("Proyecto final. Especificación de requerimientos del sistema de gestión comercial de la Constructora Torvesa (versión 0.2)", True, True, tam=14)
for _ in range(3): p("")
p("Estudiantes:", True, despues=0); p("Victor Segura Heredia", True, despues=0); p("Diego Bermeo", True)
p("")
p("Docente:", True, True, despues=0); p("Ing. Joshua Gabriel Proaño Delgado", True)
for _ in range(3): p("")
p("Quito, diciembre de 2026", True)
salto()

# ---------------- 1 ----------------
h1("1. Datos generales")
tabla("Datos del trabajo", ["Campo", "Contenido"], [
 ["Estudiantes", "Victor Segura Heredia y Diego Bermeo"],
 ["Proyecto de titulación", "Diseño de un sistema de automatización para la gestión comercial en la Constructora Torvesa"],
 ["Sistema", "TEAMSLASH, un prototipo que recibe los pedidos de cotización, avisa al equipo comercial y guarda el historial de cada cliente"],
 ["Prototipo en línea", "https://teamslash-torvesa.vercel.app"],
 ["Versión del documento", "0.2, del 1 de diciembre de 2026"],
 ["Revisión formal", "J. S. M. A., estudiante de la UPS de otra tesis, el 30 de noviembre de 2026"],
 ["Archivo de apoyo", "Hoja de cálculo con la trazabilidad y el registro de cambios (se entrega junto con este documento)"],
], [4.5, 11.5])
p("Este documento no parte de cero. Desde mayo de 2026 venimos trabajando en la tesis sobre Torvesa, y todo lo que hicimos en estos meses está guardado con su fecha en la carpeta de trabajo de la tesis, que llevamos como una bóveda de notas con su historial de cambios. Ahí están el censo al personal, el primer prototipo, la elicitación de octubre, los Deberes 1 y 2 y las sesiones de validación. Para armar esta especificación juntamos esa información y la ordenamos con lo que vimos en clase, así que cada cifra que aparece aquí se puede rastrear hasta el documento de donde salió.")
p("Usamos Claude, un asistente de inteligencia artificial, como apoyo para ordenar ese material, proponer la redacción y revisar que los requerimientos no se contradigan entre sí. Las entrevistas, las decisiones de prioridad, la revisión de cada cambio y la versión final las hicimos nosotros, y por eso también respondemos por lo que dice el documento. Todas las tablas y figuras son de elaboración propia.")

# ---------------- 2 ----------------
h1("2. El problema y lo que hace el sistema")
p("En Torvesa los pedidos de cotización llegan sobre todo al WhatsApp personal de los socios y los ingenieros, que pasan buena parte del día en obra. En el censo que hicimos en mayo de 2026 a las 5 personas de la gerencia y la operación, 4 dijeron que reciben clientes en su celular personal, el 40 % revisa los mensajes cada 3 o 4 horas y el 20 % solo al llegar a casa. El resultado es que nadie se entera a tiempo, no hay un responsable claro y, si un vendedor se va, el historial del cliente se va con su teléfono. Además, 4 de las 5 personas dijeron que un cliente se enfría si no se le contesta en menos de 15 minutos, y de ahí sale la meta de tiempo que usamos en todo el documento.")
p("El sistema que especificamos hace 4 cosas, en este orden:")
vin(["recibe la solicitud desde un formulario web y le confirma al cliente que lo van a contactar",
     "avisa al equipo comercial en segundos y deja que una persona la tome como responsable",
     "guarda la ficha y el historial de cada cliente, para que cualquiera del equipo pueda retomarlo",
     "registra lo que pasa con cada solicitud de forma que no se pueda cambiar sin que se note"])
p("Quedan fuera la negociación, la facturación, el avance de obra, el envío automático de cotizaciones y una aplicación móvil propia, porque no son parte de la atención comercial o porque no se pueden construir antes del 4 de enero de 2027.")

# ---------------- 3 ----------------
h1("3. Interesados")
p("Antes de escribir los requerimientos ubicamos a todos los que tienen algo que ver con el sistema. La Figura 1 los ordena por qué tan cerca están del uso diario, y nos sirvió para decidir a quién validar: no tenía sentido preguntarle a la tutora cómo se toma una solicitud, pero sí a alguien que atiende pedidos todos los días.")
figura(D / "2026-12-01_Cebolla_Interesados_v0.2.png", "Diagrama de cebolla de los interesados del sistema", 16)

# ---------------- 4 ----------------
salto()
h1("4. Requerimientos")
h2("4.1 Cómo leer las tablas")
p("Cada requerimiento tiene los datos que vimos en clase para un requerimiento bien especificado: un identificador único, un título corto, la descripción, el tipo, la prioridad, el criterio de aceptación, el actor que lo usa y de qué otros requerimientos depende. Todos se escriben como \"el sistema deberá\" y ninguno nombra un producto comercial, porque el requerimiento dice qué se necesita y no con qué se programa.")
p("La prioridad tiene 4 niveles. Alta quiere decir que sin ese requerimiento el sistema no sirve, media que debería estar, baja que entra si alcanza el tiempo, y \"no entra en esta entrega\" que ya está definido pero se construye después. El estado dice si el requerimiento ya lo revisó una persona que hace este trabajo (validado), si todavía no (propuesto) o si quedó para después (postergado).")
p("Son 32 requerimientos, y conviene explicar de dónde sale ese número. En el Deber 1 teníamos 10, que eran los del flujo principal. Al juntarlos con la elicitación de octubre y con lo que pidió el jefe de ventas en la validación del 22 de noviembre llegamos a 25 en la versión 0.1. La revisión formal encontró que 3 de ellos pedían dos o más cosas a la vez, así que los separamos y salieron 5 nuevos, y se sumaron 2 más: el que pidió A. C. en la validación del 30 de noviembre y el que corrige qué pasa cuando falla un aviso. Para no mezclar formatos de identificador, los 25 originales conservan su número y los nuevos van del RQ-26 al RQ-32.")
p("Los requerimientos están agrupados en 7 módulos y en el orden en que unos habilitan a otros. Por ejemplo, sin el registro de la solicitud (RQ-01) no hay nada que avisar (RQ-02), y sin las cuentas individuales (RQ-20) no se puede saber quién tomó una solicitud (RQ-04).")

h2("4.2 Requerimientos por módulo")
for mid, mnom, mtxt in MODULOS:
    filas = []
    for r in [x for x in R if x[1] == mid]:
        (rid, _, tit, desc, tipo, pri, crit, actor, dep, orig, nec, hu, pant, est, val, cam) = r
        filas.append([rid, [(tit, "negrita"), desc, (f"Tipo: {tipo.lower()}. Actor: {actor.lower() if actor not in ('Sistema',) else 'el propio sistema'}. Depende de: {dep}. Origen: {orig}.", "chico")],
                      [pri, (est, "chico")], crit])
    tabla(f"Módulo {mid}. {mnom}", ["ID", "Requerimiento", "Prioridad", "Criterio de aceptación"], filas, [1.7, 8.0, 2.2, 4.6], 10, nota=mtxt)

h2("4.3 Por qué hay tan pocos de prioridad alta")
cuenta = {k: sum(1 for x in R if x[5] == k) for k in ("Alta", "Media", "Baja", "No entra en esta entrega")}
tabla("Requerimientos por prioridad", ["Prioridad", "Cantidad", "Qué incluye"], [
 ["Alta", str(cuenta["Alta"]), "Registrar la solicitud y confirmar al cliente, el consentimiento, el aviso al equipo, las cuentas individuales, la toma con un solo responsable y la hora del primer contacto"],
 ["Media", str(cuenta["Media"]), "Asignación por la gerencia, recordatorio de los 15 minutos, estados, ficha e historial, registro sellado y borrado de datos"],
 ["Baja", str(cuenta["Baja"]), "Reporte de los lunes y todo lo del borrador de cotización con IA"],
 ["No entra en esta entrega", str(cuenta["No entra en esta entrega"]), "Uso sin señal y la medición de facilidad de uso"],
], [3.5, 2.0, 10.5])
p("No todo puede ser prioritario, así que dejamos en alta solo lo que hace falta para que una solicitud llegue, alguien se entere y quede claro quién la atiende. Las cuentas individuales subieron a alta aunque al inicio estaban en media, porque la toma de la solicitud necesita saber quién la tomó y un requerimiento de prioridad alta no puede depender de uno de prioridad menor. El borrador con IA quedó en baja para esta entrega porque es lo más caro de construir y depende de un servicio externo, pero sigue siendo parte de la tesis. Creemos que así la prioridad refleja lo que de verdad se puede construir antes del 4 de enero.")

# ---------------- 5 ----------------
salto()
h1("5. Historias de usuario")
p("Las historias siguen la plantilla de Cohn (2004): quién la usa, qué quiere y para qué. Cada una tiene criterios de aceptación en formato Dado, Cuando, Entonces, que incluyen también el caso en que algo sale mal. La estimación está en puntos de historia, comparando unas con otras, y la HU-06 se dividió en 3 historias porque pedía demasiado para un solo sprint y no pasaba la revisión INVEST de Wake (2003).")
filas = []
for (hid, tit, hist, crits, rqs, pri, pts) in HU:
    filas.append([hid, [(tit, "negrita"), hist], [f"{i}. {c}" for i, c in enumerate(crits, 1)], [rqs, (f"Prioridad {pri.lower()}, {pts} puntos", "chico")]])
tabla("Historias de usuario con sus criterios de aceptación", ["ID", "Historia", "Criterios de aceptación", "Requerimientos"], filas, [1.5, 5.0, 7.0, 3.0], 9.5)

# ---------------- 6 ----------------
h1("6. Conflictos y solicitudes de cambio")
h2("6.1 Cuando los usuarios no coincidieron")
p("Las dos personas que validaron el sistema trabajan en cosas parecidas pero no iguales, porque una vende y la otra compra, y en 3 puntos dijeron cosas distintas. Lo resolvimos con lo que ellos mismos explicaron y no por gusto nuestro.")
tabla("Conflictos y cómo se resolvieron", ["Tema", "Qué dijo cada uno", "Cómo lo resolvimos"], [
 ["Plazo para contactar al cliente", "El jefe de ventas dijo que 15 minutos es realista. A. C. dijo que en compras sería presión, porque allá tienen unas 48 horas", "Se quedan los 15 minutos, porque el sistema atiende a clientes de afuera que pueden irse con otra constructora. La meta no aplica a compras internas"],
 ["Quién asigna la solicitud", "El jefe de ventas quiere que asigne el jefe según la carga. A. C. propuso asignar en automático según el área", "Asigna la gerencia a mano, porque en un equipo pequeño la carga cambia cada día. La asignación automática queda para después"],
 ["Teléfono en el aviso", "El jefe de ventas lo quería para llamar más rápido. La ley de protección de datos pide mostrar solo lo necesario", "El teléfono queda en la ficha del cliente, a un clic del aviso"],
], [3.3, 6.2, 6.5])
h2("6.2 Solicitudes de cambio")
p("Cada pedido de cambio de un usuario pasó por los mismos pasos que vimos en clase: se anotó la solicitud, se revisó a qué requerimientos y pantallas afecta, el equipo decidió si se acepta, se rechaza o se deja para después, se actualizó el documento y se le contó a Diego para el prototipo. El detalle con el esfuerzo y el riesgo de cada uno está en la hoja de registro de cambios.")
tabla("Solicitudes de cambio de los usuarios (SC)", ["N.º", "Fecha", "Pedida por", "Qué pidió", "Decisión", "Qué cambió"],
      [list(x) for x in SC], [1.4, 1.6, 2.2, 4.4, 3.9, 2.9], 9.5)

# ---------------- 7 ----------------
salto()
h1("7. Validación y verificación")
p("Son dos revisiones distintas y por eso las hicimos con personas distintas. Validar es preguntarle a quien va a usar el sistema si lo que pedimos le sirve, y verificar es revisar si lo que escribimos está bien escrito, sin ambigüedades y con una prueba clara. Para validar buscamos a personas que hacen este trabajo todos los días, y para verificar a un compañero de otra tesis, que mira el documento sin conocer el caso.")
h2("7.1 Validación con usuarios")
tabla("Sesiones de validación", ["Dato", "Primera sesión", "Segunda sesión"], [
 ["Fecha", "22 de noviembre de 2026", "30 de noviembre de 2026"],
 ["Participante", "C. A. R. S., jefe de equipo de ventas de otra empresa del sector", "A. C., especialista de compras de otra empresa"],
 ["Cómo se hizo", "Entrevista por videollamada (35 minutos) con un cuestionario de 16 frases sobre las historias", "Entrevista de 5 preguntas en persona, recorrido guiado del prototipo y, al final, ella lo usó por unos minutos"],
 ["Lo que cambió", "La definición de cliente atendido, la asignación por la gerencia, el aviso a los 15 y 30 minutos y los datos del aviso y de la ficha", "El formulario pide los datos mínimos del pedido (RQ-31). Confirmó el historial, el borrador como referencia y que los precios de proveedores no salen de la empresa"],
 ["Respaldo", "Cuestionario e informe firmados con firma electrónica", "Informe firmado (anexo A) y fotos"],
], [3.0, 6.5, 6.5])
p("Ninguna de las dos personas trabaja en Torvesa. Las usamos como usuarios representativos porque todavía no tenemos la autorización para recoger datos de personas dentro de la empresa, así que sus respuestas validan que el flujo se entiende y sirve, pero no reemplazan los datos de Torvesa.")
figura(D / "evidencias_IR/foto1_anexoH.jpg", "Recorrido guiado del prototipo con A. C. el 30 de noviembre de 2026", 11)
figura(D / "evidencias_IR/foto4_anexoH.jpg", "Al final de la sesión, A. C. usa el prototipo", 11, "Las caras están difuminadas. Los originales los guarda el equipo y no se publican.")

h2("7.2 Revisión formal de un compañero")
p("La revisión la hizo J. S. M. A., estudiante de la UPS cuya tesis trata sobre la gestión de talento humano en pequeñas empresas. Le tomó unos 30 minutos. Usó una lista de 20 preguntas: las 10 características de un buen requerimiento de la norma ISO/IEC/IEEE 29148, las 7 que pidió el docente en clase (un solo formato de identificador, métricas que no se contradicen, los mismos términos, casos de excepción, factibilidad, valor real y sin productos comerciales) y 3 sobre el documento completo. Encontró 12 defectos, los revisamos uno por uno contra el documento y todos se corrigieron en esta versión. El 1 de diciembre el revisor confirmó que los 12 quedaron corregidos y aceptó que aparezcan sus iniciales y el tema de su tesis.")
tabla("Defectos de la revisión formal y su corrección", ["N.º", "Dónde", "Qué encontró", "Cómo lo corregimos", "Gravedad"],
      [[str(n), d, q, c, g] for (n, d, q, c, g) in DEF], [0.9, 1.9, 5.5, 5.5, 2.2], 9.5,
      nota="La gravedad la puso el revisor: alta si cambia lo que se construye, media si confunde y baja si es de forma. El defecto más importante fue el 9, porque un aviso que falla en silencio es justo el problema que el sistema quiere resolver.")
p("Un segundo compañero, M. C., también devolvió la lista el 30 de noviembre. La está completando, y su revisión se suma en la siguiente versión.")

h2("7.3 Revisión del prototipo en línea")
p("El 1 de diciembre revisamos el prototipo publicado contra esta especificación, para saber qué parte ya está construida. El prototipo es anterior a los cambios de noviembre, así que era de esperar que esos cambios todavía no estén en el código. Lo que encontramos lo declaramos como defectos conocidos, y Diego ya tiene la lista ordenada por prioridad.")
tabla("Estado del prototipo frente a los requerimientos", ["Ya funciona", "Todavía falta"], [
 ["Consentimiento con aviso de privacidad (RQ-18)", "Quitar el teléfono y el correo del aviso al equipo (RQ-02)"],
 ["Registro de la solicitud en menos de 1 segundo en la prueba (RQ-01)", "Pedir el tipo de obra y la descripción (RQ-31) y reintentar el aviso si falla (RQ-32)"],
 ["Un solo responsable al tomar la solicitud (RQ-04)", "Cuentas individuales y asignación por la gerencia (RQ-20, RQ-25 y RQ-28 a RQ-30)"],
 ["Motivo de pérdida obligatorio (RQ-07)", "Aviso a la gerencia a los 30 minutos y no a los 15 (RQ-06)"],
 ["Registro de eventos sellado y su revisión (RQ-15 a RQ-17)", "Los nombres de los estados (RQ-05) y el enlace a la ficha del cliente"],
], [8.0, 8.0])

# ---------------- 8 ----------------
h1("8. Trazabilidad y control de versiones")
p("Cada requerimiento se puede seguir hacia atrás, hasta la necesidad y la persona que lo pidió, y hacia adelante, hasta la historia, la pantalla del prototipo y la prueba. Por ejemplo, la necesidad de tener un solo registro de solicitudes da origen al RQ-31, que se cuenta en la HU-01, se ve en el formulario y se prueba con 10 envíos sin descripción, y fue A. C. quien lo pidió. Esa cadena está completa para los 32 requerimientos en la hoja de trazabilidad, junto con la columna del defecto de la revisión que tocó a cada uno.")
tabla("Control de versiones", ["Versión", "Fecha", "Quién", "Qué cambió"], [
 ["0.1", "30-nov-2026", "Victor Segura y Diego Bermeo", "Primera versión completa, con las dos validaciones. Se envió a la revisión formal"],
 ["0.2", "1-dic-2026", "Victor Segura y Diego Bermeo", "Corrige los 12 defectos de la revisión, agrega el pedido de A. C. y el aviso que falla, y usa un solo formato de identificador"],
 ["1.0", "Al probar el prototipo", "El equipo, con la aprobación de la gerencia de Torvesa", "Línea base: la primera versión probada. Desde ahí, todo cambio pasa por el registro de cambios"],
], [1.8, 2.8, 4.2, 7.2])

h1("9. Siguiente fase")
p("Hoy el prototipo corre en dos servicios en la nube que se encargan solos del servidor. Cuando el sistema esté estable, lo vamos a pasar a un servidor privado virtual propio (VPS), por ejemplo uno de Hostinger, para tener un costo fijo y todo en un solo lugar. Esto no cambia ningún requerimiento, porque el sistema hace lo mismo y solo cambia dónde corre, pero sí suma trabajo para nosotros, como las actualizaciones y las copias de seguridad, y antes de usar datos reales hay que revisar lo que pide la ley de protección de datos sobre guardarlos fuera del país.")

# ---------------- Glosario y referencias ----------------
h1("Términos usados")
tabla("Términos del documento", ["Término", "Qué quiere decir aquí"], [
 ["Solicitud", "Pedido de cotización o de información que hace un cliente"],
 ["Primer contacto", "El momento en que el asesor logra hablar con el cliente. Una llamada sin respuesta no cuenta"],
 ["Criterio de aceptación", "La prueba que dice si el requerimiento se cumple o no, con un número o con un sí o un no"],
 ["Validar y verificar", "Validar es preguntar si el requerimiento es el correcto. Verificar es revisar si está bien escrito"],
 ["Solicitud de cambio (SC)", "Pedido de un usuario para cambiar algo ya especificado"],
 ["Línea base", "La versión oficial de referencia. Desde ahí todo cambio se registra"],
 ["Registro sellado", "Registro de eventos donde cada evento guarda una huella del anterior, así que cambiar uno se nota"],
 ["Ley de protección de datos (LOPDP)", "Ley Orgánica de Protección de Datos Personales del Ecuador, de 2021"],
], [5.0, 11.0])
h1("Referencias")
for ref in [
 "Asamblea Nacional del Ecuador. (2021). Ley Orgánica de Protección de Datos Personales. Registro Oficial, Quinto Suplemento n.º 459, 26 de mayo de 2021.",
 "Cohn, M. (2004). User stories applied: For agile software development. Addison-Wesley.",
 "ISO/IEC/IEEE. (2018). ISO/IEC/IEEE 29148:2018. Systems and software engineering. Life cycle processes. Requirements engineering.",
 "Proaño, J. (2026). Especificación de requerimientos [Diapositivas de clase]. Ingeniería de Requerimientos, Usabilidad y UX, Universidad Politécnica Salesiana.",
 "Wake, B. (2003, 17 de agosto). INVEST in good stories, and SMART tasks. XP123. https://xp123.com/invest-in-good-stories-and-smart-tasks/",
]:
    par = doc.add_paragraph(ref); par.paragraph_format.left_indent = Cm(1.27); par.paragraph_format.first_line_indent = Cm(-1.27)

salto()
h1("Anexo A. Informe firmado de la sesión con A. C.")
p("La firma y el nombre están tapados. El original lo guarda el equipo.")
for i in (1, 2):
    im = doc.add_paragraph(); im.alignment = WD_ALIGN_PARAGRAPH.CENTER
    im.add_run().add_picture(str(D / f"evidencias_IR/informe_AC_p{i}.png"), width=Cm(14.5))

# número de página
sec = doc.sections[0]; fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = fp.add_run(); f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); it = OxmlElement("w:instrText"); it.text = "PAGE"
f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end"); r._r.append(f1); r._r.append(it); r._r.append(f2)
doc.core_properties.title = "SRS TEAMSLASH v0.2"; doc.core_properties.author = "Victor Segura Heredia y Diego Bermeo"
doc.save(OUT); print("docx", OUT)
print("pdf", a_pdf(OUT))
