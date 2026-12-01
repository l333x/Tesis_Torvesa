import io, subprocess, sys
from pathlib import Path
D = Path("F:/Obsidian/Tesis_Torvesa/07_Flujos_Diseno")
OUT = Path(sys.argv[1])
U = lambda p: (D / p).as_uri()

def barras(datos, ancho=380, alto=200, acento=0):
    mx = max(v for _, v in datos); n = len(datos); bw = (ancho - 40) / n
    s = [f'<svg viewBox="0 0 {ancho} {alto}" width="{ancho}" height="{alto}">']
    for i, (et, v) in enumerate(datos):
        h = (alto - 60) * v / mx; x = 20 + i * bw + 8; y = alto - 30 - h
        col = "#B5652B" if i == acento else "#8A93A0"
        s.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{bw-16:.0f}" height="{h:.0f}" fill="{col}"/>')
        s.append(f'<text x="{x+(bw-16)/2:.0f}" y="{y-6:.0f}" text-anchor="middle" font-size="18" font-weight="700" fill="#1B2430">{v}</text>')
        s.append(f'<text x="{x+(bw-16)/2:.0f}" y="{alto-10}" text-anchor="middle" font-size="13" fill="#3A4452">{et}</text>')
    s.append(f'<line x1="14" y1="{alto-30}" x2="{ancho-14}" y2="{alto-30}" stroke="#D6CBB5"/></svg>')
    return "".join(s)

def marcador(activa):
    partes = ["Problema", "Requerimientos", "Validación", "Prototipo", "Siguiente fase"]
    return '<div class="marc">' + "".join(f'<span class="{"on" if p == activa else ""}">{p}</span>' for p in partes) + "</div>"

def slide(sec, titulo, cuerpo, fuente=""):
    return (f'<section class="slide">{marcador(sec)}<h2>{titulo}</h2><div class="cuerpo">{cuerpo}</div>'
            f'<div class="pie">{fuente}</div></section>')

S = []
S.append(f'''<section class="slide portada"><div class="pt-txt"><div class="mat">Ingeniería de Requerimientos, Usabilidad y UX · UPS</div>
<h1>Qué debe hacer el sistema de <em>Torvesa</em> y cómo comprobamos que lo hace</h1>
<p class="ptsub">Proyecto final · Especificación de requerimientos, versión 0.2</p>
<p class="aut">Victor Segura Heredia y Diego Bermeo<br>Docente: Ing. Joshua Gabriel Proaño Delgado · diciembre de 2026</p></div>
<div class="pt-foto" style="background-image:url('{U("evidencias_IR/foto4_anexoH.jpg")}')"></div></section>''')

S.append(slide("Problema", "El documento ya dice qué construir: lo revisaron 2 personas que hacen este trabajo y un compañero de otra tesis", '''
<div class="tres">
<div class="tj"><div class="et">El problema</div><div class="num">4 de 5</div><p>personas de Torvesa reciben a sus clientes en su WhatsApp personal, y nadie sabe quién atiende cada pedido.</p></div>
<div class="tj"><div class="et">Lo que hicimos</div><div class="num">32</div><p>requerimientos en una sola lista, cada uno con su prioridad y una prueba que dice si se cumple o no.</p></div>
<div class="tj"><div class="et">La revisión</div><div class="num">12</div><p>errores de redacción encontrados por un compañero, todos corregidos y confirmados por él.</p></div></div>
<div class="reco"><span>Lo que sigue</span> Llevar al prototipo primero los Must y los cambios que pidieron los usuarios.</div>''',
 "Fuente: censo al personal de Torvesa (mayo de 2026) y especificación de requerimientos, versión 0.2."))

S.append(slide("Problema", "Los pedidos llegan a celulares personales y el cliente se enfría antes de que alguien lo llame", f'''
<div class="dos"><div>{barras([("Usan su WhatsApp", 4), ("Piden 15 minutos", 4), ("Quieren motivos", 3)], 430, 230)}
<p class="nota">Personas, de las 5 de la gerencia y la operación que respondieron el censo.</p></div>
<ul class="lista"><li>El 40 % revisa los mensajes cada 3 o 4 horas, porque pasa el día en obra.</li>
<li>Cada cotización se arma casi desde cero.</li><li>Si un vendedor se va, el historial del cliente se va con su celular.</li></ul></div>''',
 "Fuente: censo al personal de Torvesa, mayo de 2026."))

S.append(slide("Requerimientos", "La información no parte de cero: sale de lo que venimos documentando en la tesis desde mayo", '''
<table class="t"><tr><th>Con personas</th><th>Con documentos</th></tr>
<tr><td>Censo a las 5 personas clave de Torvesa (mayo)</td><td>Primer prototipo con 10 envíos de prueba (julio)</td></tr>
<tr><td>Encuesta a 7 personas sobre qué funciones valoran (noviembre)</td><td>Revisión de la ley de protección de datos</td></tr>
<tr><td>Entrevista con un jefe de ventas de otra empresa (22 de noviembre)</td><td>Comparación con herramientas que ya existen</td></tr>
<tr><td>Entrevista y prueba del prototipo con una especialista de compras (30 de noviembre)</td><td>Dibujo del proceso como se hace hoy</td></tr></table>
<p class="nota">Todo está guardado con su fecha en la carpeta de trabajo de la tesis. Usamos un asistente de IA para ordenarlo y redactarlo, y las decisiones y la revisión final son nuestras.</p>''',
 "Fuente: especificación de requerimientos, versión 0.2, secciones 1 y 7."))

S.append(slide("Requerimientos", "Antes de escribir ubicamos a los interesados, y eso nos dijo a quién preguntarle", f'''
<div class="fig"><img src="{U("2026-12-01_Cebolla_Interesados_v0.2.png")}" style="max-height:390px"></div>''',
 "Fuente: especificación de requerimientos, versión 0.2, sección 3."))

S.append(slide("Requerimientos", "De 32 requerimientos solo 7 son Must, porque no todo puede ser urgente", f'''
<div class="dos"><div>{barras([("Must", 7), ("Should", 17), ("Could", 6), ("Won't", 2)], 420, 240)}</div>
<div><p style="margin:0 0 8px"><b>Los 7 Must</b> (los que tienen que estar) son lo mínimo para que el sistema sirva:</p>
<ul class="lista"><li>guardar la solicitud y confirmarle al cliente</li><li>pedir su permiso para usar sus datos</li><li>avisar al equipo, sin mostrar teléfono ni correo</li>
<li>que cada persona entre con su propia cuenta</li><li>un solo responsable y la hora real en que habló con el cliente</li></ul></div></div>''',
 "Fuente: especificación de requerimientos, versión 0.2, sección 5.3 (priorización MoSCoW)."))

S.append(slide("Requerimientos", "Cada historia de usuario trae su prueba, incluido el caso en que algo sale mal", '''
<div class="hu"><div class="hu-t">Ejemplo: el recordatorio a los 15 minutos</div>
<p>Como gerente, quiero que una solicitud sin atención se le recuerde primero al equipo y me llegue a mí solo si sigue sin atención, para que la tome a tiempo quien esté disponible.</p>
<p><b>Dada</b> una solicitud en la que nadie habló con el cliente, <b>cuando</b> llega al minuto 15, <b>entonces</b> sale un recordatorio al equipo.</p>
<p><b>Dado</b> que sigue igual, <b>cuando</b> llega al minuto 30, <b>entonces</b> se avisa a la gerencia una sola vez.</p>
<p class="nuevo">El compañero que revisó notó que la prueba decía "tomada" y el requerimiento decía "sin contacto", así que ahora los dos dicen lo mismo.</p></div>''',
 "Fuente: especificación de requerimientos, versión 0.2, sección 5 (9 historias)."))

S.append(slide("Validación", "Dos personas de otras empresas probaron el flujo, y cuando no coincidieron decidimos con lo que ellas explicaron", f'''
<div class="dos"><div class="fig"><img src="{U("evidencias_IR/foto1_anexoH.jpg")}" style="max-height:330px"></div>
<div><table class="t"><tr><th>Qué pasó</th><th>Qué decidimos</th></tr>
<tr><td>Ella dijo que los pedidos incompletos hacen perder tiempo</td><td class="ok">Aceptado: el formulario pide el tipo de obra y la descripción</td></tr>
<tr><td>Él dijo que 15 minutos es realista y ella que en compras es presión, porque allá tienen 48 horas</td><td>Se quedan los 15 minutos, porque son clientes que pueden irse con otra constructora</td></tr>
<tr><td>Él quería ver el teléfono del cliente en el aviso</td><td class="no">No se aceptó: por la ley de datos queda en la ficha</td></tr></table></div></div>''',
 "Fuente: informes de las sesiones del 22 y del 30 de noviembre, firmados por los participantes. Las caras están difuminadas."))

S.append(slide("Validación", "La revisión de un compañero encontró 12 errores, y el más grave era que un aviso fallido se perdía sin que nadie lo supiera", f'''
<div class="dos"><div>{barras([("Graves", 6), ("Medios", 5), ("Leves", 1)], 380, 230)}<p class="nota">Según el revisor. Le tomó unos 30 minutos, con 20 preguntas de la norma y de las que pidió el docente.</p></div>
<div class="hu"><div class="hu-t">Cómo lo corregimos</div><p>Si el aviso al equipo falla, el sistema lo vuelve a intentar hasta 3 veces y, si sigue fallando, deja la solicitud en una lista de pendientes, sin mandar el mismo aviso dos veces.</p>
<p class="nota">Los demás eran requerimientos que pedían dos cosas a la vez o tiempos que no coincidían con su prueba.</p></div></div>''',
 "Fuente: lista de revisión del 30 de noviembre de 2026. El revisor confirmó las correcciones el 1 de diciembre."))

S.append(slide("Validación", "Cada requerimiento se puede seguir desde la necesidad hasta la prueba, y cada cambio deja quién lo decidió", '''
<div class="cadena"><div>Necesidad<br><small>un solo registro de pedidos</small></div><span>→</span><div>Requerimiento<br><small>pedir los datos mínimos</small></div><span>→</span><div>Historia<br><small>envío desde la web</small></div><span>→</span><div>Pantalla<br><small>formulario</small></div><span>→</span><div>Prueba<br><small>10 envíos incompletos</small></div><span>→</span><div>Quién lo pidió<br><small>A. C., 30 de noviembre</small></div></div>
<ul class="lista"><li>La hoja de trazabilidad tiene esa cadena para los 32 requerimientos.</li>
<li>El registro de cambios guarda los 6 pedidos de los usuarios (3 aceptados, 1 rechazado y 2 para después) y los 12 errores de la revisión.</li></ul>''',
 "Fuente: hoja de trazabilidad y registro de cambios, versión 0.2."))

S.append(slide("Prototipo", "El prototipo ya hace lo básico, y lo que falta está anotado y ordenado por prioridad", '''
<div class="dos"><div><div class="col-t ok">Ya funciona</div><ul class="lista"><li>El permiso del cliente para usar sus datos</li><li>Guardar la solicitud en menos de 1 segundo</li><li>Un solo responsable por solicitud</li><li>El registro de lo que pasa, que no se puede alterar sin que se note</li></ul></div>
<div><div class="col-t no">Lo que falta</div><ul class="lista"><li>Sacar el teléfono y el correo del aviso</li><li>Pedir el tipo de obra y la descripción</li><li>Cuentas propias y asignación por la gerencia</li><li>Que un aviso que falla no se pierda</li></ul></div></div>''',
 "Fuente: revisión del prototipo en línea del 1 de diciembre de 2026."))

S.append(slide("Siguiente fase", "Lo que sigue es que el prototipo alcance al documento", '''
<ol class="pasos"><li>Corregir el prototipo empezando por los Must.</li>
<li>Probarlo contra cada criterio de aceptación y cerrar la versión 1.0 del documento.</li>
<li>Desde la 1.0, todo cambio pasa por el registro de cambios.</li>
<li>Más adelante, llevar el sistema a un servidor propio para tener un costo fijo.</li></ol>
<div class="reco"><span>En una frase</span> Ya sabemos qué construir, para quién y cómo comprobarlo.</div>''', ""))

CSS = '''@page{size:960px 540px;margin:0} *{box-sizing:border-box} body{margin:0;font-family:"Source Sans 3",Arial,sans-serif;color:#1B2430}
.slide{width:960px;height:540px;background:#F5F1E8;padding:26px 44px 0;position:relative;page-break-after:always;overflow:hidden}
.marc{display:flex;gap:18px;font-size:11px;color:#6B7280;margin-bottom:10px}.marc .on{color:#B5652B;font-weight:600;border-bottom:2px solid #B5652B}
h2{font-family:Archivo,Arial,sans-serif;font-size:25px;line-height:1.2;margin:0 0 16px;font-weight:700;max-width:860px}
.cuerpo{font-size:15px;line-height:1.4}.pie{position:absolute;bottom:14px;left:44px;right:44px;font-size:10px;color:#6B7280}
.tres{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}.tj{background:#fff;border-top:3px solid #B5652B;padding:14px 16px}
.et{font-size:12px;color:#6B7280}.num{font-family:Archivo,Arial;font-size:34px;font-weight:800;color:#B5652B;margin:4px 0;font-variant-numeric:tabular-nums;white-space:nowrap}
.tj p{margin:0;font-size:14px}.reco{background:#1B2430;color:#F5F1E8;padding:14px 18px;margin-top:20px;font-size:15px}.reco span{color:#E3A35F;font-weight:600;margin-right:8px}
.dos{display:grid;grid-template-columns:1fr 1fr;gap:28px;align-items:start}.lista{margin:0;padding-left:18px}.lista li{margin:0 0 8px}
.nota{font-size:12px;color:#6B7280;margin:6px 0}.fig{text-align:center}.fig img{max-width:100%;border:1px solid #D6CBB5;background:#fff}
.t{border-collapse:collapse;width:100%;font-size:13.5px;border-top:1.5px solid #1B2430;border-bottom:1.5px solid #1B2430}
.t th{background:#E8DDC8;text-align:left;padding:6px 8px}.t td{padding:6px 8px;border-bottom:.5px solid #D6CBB5;vertical-align:top}
.ok{color:#4E7A5A;font-weight:600}.no{color:#9C3D27;font-weight:600}.col-t{font-family:Archivo;font-size:16px;margin-bottom:8px}
.hu{background:#fff;border-left:4px solid #B5652B;padding:12px 18px}.hu p{margin:6px 0}.hu-t{font-family:Archivo;font-weight:700;font-size:16px}
.nuevo{background:#F5F1E8;padding:8px 10px}
.cadena{display:flex;align-items:center;gap:6px;margin:6px 0 22px}.cadena div{background:#fff;border:1px solid #D6CBB5;padding:10px 8px;text-align:center;font-weight:600;font-size:13px;flex:1}
.cadena small{font-weight:400;color:#6B7280}.cadena span{color:#B5652B;font-size:20px}
.pasos{padding-left:22px;margin:0}.pasos li{margin-bottom:10px}
.portada{display:grid;grid-template-columns:55% 45%;padding:0;background:#1B2430;color:#F5F1E8}
.pt-txt{padding:56px 40px 30px 48px;display:flex;flex-direction:column;justify-content:center}.mat{font-size:12px;color:#E3A35F;margin-bottom:16px}
.portada h1{font-family:Archivo;font-size:34px;line-height:1.15;margin:0 0 14px}.portada em{font-style:normal;color:#E3A35F}
.ptsub{font-size:15px;color:#D6CBB5;margin:0 0 40px}.aut{font-size:13px;color:#D6CBB5;margin:0}
.pt-foto{background-size:cover;background-position:center}'''
html = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Defensa SRS TEAMSLASH</title><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@600;700;800&family=Source+Sans+3:wght@400;600&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>{"".join(S)}</body></html>'
hp = OUT.with_suffix(".html"); io.open(hp, "w", encoding="utf-8").write(html)
subprocess.run([r"C:\Program Files\Google\Chrome\Application\chrome.exe", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                "--virtual-time-budget=8000", f"--print-to-pdf={OUT}", hp.as_uri()], check=True, capture_output=True)
print("ok", len(S))
