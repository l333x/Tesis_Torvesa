"""Dibuja las figuras propias de la tesis en figuras/*.png. Uso: python -X utf8 figuras.py [nombre ...]"""
import sys, os
from playwright.sync_api import sync_playwright
N, C, G, L, R = '#0D1F3A', '#B87333', '#5A6475', '#EDF1F7', '#A32626'
W = 1200
class Fig:
    def __init__(s, h): s.o, s.h = [], h
    def t(s, x, y, a, sz=19, f=N, an='middle', b=400, it=False):
        a = a.split('/') if isinstance(a, str) else a; y0 = y - (len(a)-1)*sz*.6 + sz*.35
        for i, l in enumerate(a): s.o.append(f'<text x="{x}" y="{y0+i*sz*1.2:.1f}" text-anchor="{an}" font-size="{sz}" fill="{f}" font-weight="{b}"{" font-style=%sitalic%s" % (chr(34), chr(34)) if it else ""}>{l}</text>')
    def caja(s, x, y, w, h, a, f=L, tx=N, b=N, sz=19, gr=400, r=8): s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{b}" stroke-width="2"/>'); s.t(x+w/2, y+h/2, a, sz, tx, b=gr)
    def fl(s, *p, d=False, c=N, punta=True): s.o.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in p)}" fill="none" stroke="{c}" stroke-width="2.4"{" stroke-dasharray=%s7 6%s" % (chr(34), chr(34)) if d else ""}{" marker-end=%surl(#%s)%s" % (chr(34), "c" if c == C else "a", chr(34)) if punta else ""}/>')
    def pt(s, x, y, n, c=R): s.o.append(f'<circle cx="{x}" cy="{y}" r="15" fill="{c}"/>'); s.t(x, y, str(n), 18, '#fff', b=700)
def carriles(f, y, filas, nc, bw=168, bh=96):
    """filas = [(nombre, alto)]; devuelve función pos(fila, col) -> centro"""
    ys = []; yy = y
    for n, h in filas:
        f.o.append(f'<rect x="4" y="{yy}" width="{W-8}" height="{h}" fill="#fff" stroke="{G}" stroke-width="1.5"/><rect x="4" y="{yy}" width="46" height="{h}" fill="{N}"/>')
        a = n.split('/'); f.o.append(''.join(f'<text transform="translate({33 if len(a)==1 else 23+i*18},{yy+h/2}) rotate(-90)" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">{l}</text>' for i, l in enumerate(a)))
        ys.append(yy+h/2); yy += h
    cw = (W-62)/nc; return (lambda r, c: (56+cw*(c+.5), ys[r])), bw, bh
def nodo(o, p, a, bw, bh, **k): o.caja(p[0]-bw/2, p[1]-bh/2, bw, bh, a, sz=18, **k)
def asis():
    f = Fig(520); P, w, h = carriles(f, 4, [('Cliente', 130), ('Recibe', 130), ('Atiende', 130)], 6)
    q = {1: (0, 0, '1. Escribe al/WhatsApp de un/socio o ingeniero'), 2: (1, 0, '2. Lee el mensaje/cuando puede'), 3: (1, 1, '3. Si no puede,/lo pasa a otra/persona'), 4: (2, 1, '4. Contacta y/pide los datos/de la obra'), 5: (2, 2, '5. Prepara la/propuesta casi/desde cero'), 6: (2, 3, '6. Envía la/propuesta'), 7: (2, 4, '7. Da seguimiento/si se acuerda'), 8: (0, 4, '8. Acepta o se va/con otra empresa')}
    p = {k: P(v[0], v[1]) for k, v in q.items()}; hw, hh = w/2, h/2
    f.fl((p[1][0], p[1][1]+hh), (p[2][0], p[2][1]-hh-3)); f.fl((p[2][0]+hw, p[2][1]), (p[3][0]-hw-3, p[3][1])); f.fl((p[3][0], p[3][1]+hh), (p[4][0], p[4][1]-hh-3))
    for a, b in ((4, 5), (5, 6), (6, 7)): f.fl((p[a][0]+hw, p[a][1]), (p[b][0]-hw-3, p[b][1]))
    f.fl((p[6][0], p[6][1]-hh), (p[6][0], p[8][1]), (p[8][0]-hw-3, p[8][1])); e = P(2, 5)
    f.fl((p[7][0]+hw, p[7][1]), (e[0]-hw-3, e[1])); nodo(f, e, 'Fin: nada queda/escrito', w, h, f='#fff', b=G, tx=G)
    for k, v in q.items(): nodo(f, p[k], v[2], w, h)
    for k, n in ((2, 1), (3, 2), (5, 3), (7, 4)): f.pt(p[k][0]+hw-4, p[k][1]-hh+2, n)
    f.pt(e[0]+hw-4, e[1]-hh+2, 5)
    f.t(8, 422, 'Dónde se pierde tiempo o información', 19, an='start', b=700)
    for i, a in enumerate(['Espera hasta que alguien lee', 'Asignación informal', 'Respuesta desde cero', 'Seguimiento de memoria', 'Historia en una sola persona']):
        x, y = 24+(i % 3)*400, 458+(i//3)*40; f.pt(x, y, i+1); f.t(x+24, y, a, 18, an='start')
    return f
def tobe1():
    f = Fig(620); P, w, h = carriles(f, 4, [('Cliente', 130), ('Encargado', 130), ('Sistema', 140), ('Bóveda', 130)], 6); hw, hh = w/2, h/2
    q = dict(a=(0, 0, 'Llena el formulario/y acepta el aviso/de privacidad'), b=(2, 0, 'Guarda la solicitud/con código y hora'), c=(3, 0, 'Crea o actualiza/la ficha del cliente'), d=(2, 1, 'Avisa al equipo/con un enlace/a la ficha'), e=(1, 2, 'Pulsa "Tomar" y/queda como/responsable'), g=(1, 3, 'Abre la ficha y/lee la historia'), i=(1, 4, 'Habla con el/cliente y lo marca'), j=(0, 5, 'Recibe el/primer contacto'), k=(2, 5, 'Guarda la hora/del primer/contacto'), m=(2, 3, 'Si se cumple el/plazo, recuerda y/avisa a la gerencia'))
    p = {k: P(v[0], v[1]) for k, v in q.items()}
    f.fl((p['a'][0], p['a'][1]+hh), (p['b'][0], p['b'][1]-hh-3)); f.fl((p['b'][0], p['b'][1]+hh), (p['c'][0], p['c'][1]-hh-3)); f.fl((p['b'][0]+hw, p['b'][1]), (p['d'][0]-hw-3, p['d'][1]))
    f.fl((p['d'][0], p['d'][1]-hh), (p['d'][0], p['e'][1]), (p['e'][0]-hw-3, p['e'][1])); f.fl((p['e'][0]+hw, p['e'][1]), (p['g'][0]-hw-3, p['g'][1])); f.fl((p['g'][0]+hw, p['g'][1]), (p['i'][0]-hw-3, p['i'][1]))
    f.fl((p['i'][0], p['i'][1]-hh), (p['i'][0], p['j'][1]), (p['j'][0]-hw-3, p['j'][1])); f.fl((p['i'][0]+hw, p['i'][1]), (p['k'][0], p['i'][1]), (p['k'][0], p['k'][1]-hh-3))
    f.fl((p['d'][0]+hw, p['d'][1]), (p['m'][0]-hw-3, p['m'][1]), d=True, c=C)
    f.fl((p['c'][0]+hw, p['c'][1]), (p['g'][0]+hw+14, p['c'][1]), (p['g'][0]+hw+14, p['g'][1]+34), (p['g'][0]+hw+3, p['g'][1]+34), d=True, c=C)
    for k, v in q.items(): nodo(f, p[k], v[2], w, h, **({'f': '#FBF1E6', 'b': C} if k == 'm' else {}))
    f.t(8, 566, 'Las líneas punteadas son información que se consulta o avisos que solo salen si hacen falta.', 18, G, 'start'); f.t(8, 596, 'Cada paso deja un evento con su huella en el registro verificable.', 18, G, 'start'); return f
def tobe2():
    f = Fig(740); P, w, h = carriles(f, 4, [('Cliente', 124), ('Encargado', 134), ('Gerencia', 124), ('Agentes', 134), ('Bóveda', 124)], 6); hw, hh = w/2, h/2
    q = dict(a=(1, 0, 'Pide ayuda/desde la ficha'), b=(3, 1, 'Buscan la plantilla/y los trabajos/anteriores'), c=(3, 2, 'Preparan una/propuesta y citan/los documentos'), d=(1, 2, 'Revisa, corrige/y pone los precios'), e=(2, 3, 'Aprueba o la/devuelve con/una nota'), g=(4, 3, 'Guarda versiones,/quién aprobó/y la huella'), i=(1, 4, 'Envía la propuesta/y fija el/seguimiento'), j=(0, 4, 'Recibe la/propuesta'), k=(0, 5, 'Llama después/con una duda'), m=(1, 5, 'Otro colaborador/abre la ficha/y continúa'), n=(4, 1, 'Entrega fichas,/plantillas y/propuestas'))
    p = {k: P(v[0], v[1]) for k, v in q.items()}; v = lambda a, b, s=1: f.fl((p[a][0], p[a][1]+s*hh), (p[b][0], p[b][1]-s*(hh+3))); z = lambda a, b: f.fl((p[a][0]+hw, p[a][1]), (p[b][0]-hw-3, p[b][1]))
    f.fl((p['a'][0], p['a'][1]+hh), (p['a'][0], p['b'][1]), (p['b'][0]-hw-3, p['b'][1])); z('b', 'c'); v('c', 'd', -1); f.fl((p['d'][0]+hw, p['d'][1]), (p['e'][0], p['d'][1]), (p['e'][0], p['e'][1]-hh-3)); v('e', 'g')
    f.fl((p['e'][0]+hw, p['e'][1]), (p['i'][0], p['e'][1]), (p['i'][0], p['i'][1]+hh+3)); v('i', 'j', -1); z('j', 'k'); v('k', 'm'); f.fl((p['n'][0], p['n'][1]-hh), (p['b'][0], p['b'][1]+hh+3), d=True, c=C)
    f.fl((p['g'][0]+hw, p['g'][1]), (p['m'][0], p['g'][1]), (p['m'][0], p['m'][1]+hh+3), d=True, c=C)
    for k, x in q.items(): nodo(f, p[k], x[2], w, h)
    f.t(8, 676, 'Las líneas punteadas son información que se consulta en la bóveda.', 18, G, 'start'); f.t(8, 706, 'El sistema no envía nada por su cuenta: la propuesta siempre la manda una persona.', 18, G, 'start'); return f
def tobe3():
    f = Fig(424); P, w, h = carriles(f, 4, [('Plazo', 136), ('Seguimiento', 136), ('Cambio de/personal', 136)], 4, 236, 92)
    T = [['Se cumple el plazo y/nadie contactó al cliente', 'El sistema recuerda/al encargado', 'El sistema avisa/a la gerencia', 'La gerencia reasigna/si hace falta'], ['Llega la fecha/de seguimiento', 'El sistema recuerda/al encargado', 'Habla con el cliente/y anota en la ficha', 'Fija otra fecha o cierra/con un motivo'], ['Un colaborador/deja la empresa', 'La gerencia/registra su salida', 'El sistema muestra/sus clientes abiertos', 'Pasan a otra persona/con toda su historia']]
    for r, x in enumerate(T):
        for c, a in enumerate(x):
            p = P(r, c); nodo(f, p, a, w, h, **({'f': '#FBF1E6', 'b': C} if c == 0 else {}))
            if c: f.fl((P(r, c-1)[0]+w/2, p[1]), (p[0]-w/2-3, p[1]))
    return f
def casosuso():
    f = Fig(770); f.o.append(f'<rect x="210" y="6" width="780" height="752" rx="6" fill="#fff" stroke="{N}" stroke-width="2.5"/>'); f.t(600, 32, 'Bóveda y oficina de agentes de Torvesa', 21, b=700)
    A = {'Cliente': (90, 110), 'Encargado': (90, 420), 'Dirección': (1110, 400), 'Servicio/de IA': (90, 690), 'Reloj/del sistema': (1110, 660)}
    I = ['1. Enviar una/solicitud', '2. Recibir el aviso', '3. Registrar una/solicitud a mano', '4. Tomar y registrar/el contacto', '5. Consultar la historia/de un cliente', '6. Pedir una propuesta/a los agentes']; D = ['7. Ejercer derechos/sobre sus datos', '8. Ver el reporte/semanal', '9. Verificar/el registro', '10. Definir quién/atiende y aprueba', '11. Recordar solicitudes/sin atender', '12. Registrar cada/evento con su huella']
    pi = [(400, 118+i*118) for i in range(6)]; pd = [(800, 118+i*118) for i in range(6)]; rx, ry = 148, 44
    ln = lambda a, b: f.fl(a, b, punta=False, c=G)
    ln((130, 110), (pi[0][0]-rx, 118)); f.fl((130, 88), (230, 58), (640, 58), (690, 88), punta=False, c=G)
    for i in (1, 2, 3, 4, 5): ln((135, 420), (pi[i][0]-rx, pi[i][1]))
    ln((150, 700), (pi[5][0]-rx, 712))
    for i in (0, 1, 2, 3, 4): ln((1066, 400), (pd[i][0]+rx, pd[i][1]))
    ln((1050, 660), (pd[4][0]+rx, pd[4][1]+8)); ln((1050, 645), (pd[1][0]+rx-6, pd[1][1]+16))
    for (x, y), a in list(zip(pi, I))+list(zip(pd, D)):
        e = a.startswith('12'); f.o.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{"#FBF1E6" if e else L}" stroke="{C if e else N}" stroke-width="2.2"/>'); f.t(x, y, a, 19)
    for n, (x, y) in A.items():
        if 'IA' in n or 'Reloj' in n: f.caja(x-62, y-32, 124, 64, n, f='#fff', b=G, sz=18)
        else:
            f.o.append(f'<circle cx="{x}" cy="{y-34}" r="13" fill="#fff" stroke="{N}" stroke-width="2.5"/><path d="M{x} {y-21}V{y+12}M{x-20} {y-8}H{x+20}M{x} {y+12}L{x-15} {y+34}M{x} {y+12}L{x+15} {y+34}" stroke="{N}" stroke-width="2.5" fill="none"/>'); f.t(x, y+54, n, 20, b=700)
    return f
def modelo():
    f = Fig(640); az, co, ve = '#E3EAF5', '#F6E7D7', '#E2EFE5'
    def e(x, y, w, h, t, a, col): f.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{col}" stroke="{N}" stroke-width="2"/><path d="M{x} {y+38}H{x+w}" stroke="{N}" stroke-width="1.5"/>'); f.t(x+w/2, y+19, t, 20, b=700); [f.t(x+12, y+58+i*24, l, 17, an='start') for i, l in enumerate(a)]
    X = [6, 312, 618, 924]; w = 270
    e(X[0], 6, w, 150, 'Contacto', ['nombre', 'teléfono y correo', 'consentimiento', 'solo aquí hay datos personales'], '#F8DEDC'); e(X[1], 6, w, 150, 'Cliente', ['código', 'tipo de cliente', 'encargado actual', 'historia'], co); e(X[2], 6, w, 150, 'Solicitud', ['código y canal', 'tipo de obra y descripción', 'hora de llegada', 'hora del primer contacto'], az); e(X[3], 6, w, 150, 'Asignación', ['responsable', 'quién lo asignó', 'hora y motivo'], az)
    e(X[0], 236, w, 130, 'Plantilla', ['tipo de obra', 'rubros sin precios', 'versión'], co); e(X[1], 236, w, 156, 'Propuesta', ['código y versión', 'documentos que usó el agente', 'quién la aprobó', 'huella'], co); e(X[2], 236, w, 130, 'Nota de seguimiento', ['quién y cuándo', 'qué se acordó', 'próxima fecha'], az); e(X[3], 236, w, 130, 'Cambio de estado', ['estado y hora', 'quién lo cambió', 'motivo, si se perdió'], az)
    e(X[1], 466, 576, 110, 'Evento del registro verificable', ['qué pasó, cuándo y sobre qué código, sin datos personales', 'huella del evento y huella del anterior'], ve)
    q = lambda *p, **k: f.fl(*p, punta=False, **k)
    q((276, 80), (312, 80)); q((582, 80), (618, 80)); q((888, 80), (924, 80)); q((276, 300), (312, 300)); q((753, 156), (753, 236)); q((690, 156), (690, 196), (447, 196), (447, 236)); q((820, 156), (820, 196), (1059, 196), (1059, 236))
    f.fl((447, 392), (447, 463), d=True, c=C); f.fl((1059, 366), (1059, 520), (891, 520), d=True, c=C)
    for i, (a, k) in enumerate([('Servidor de solicitudes', az), ('Bóveda', co), ('Carpeta de contactos', '#F8DEDC'), ('Registro verificable', ve)]): f.o.append(f'<rect x="{10+i*290}" y="602" width="22" height="22" fill="{k}" stroke="{N}"/>'); f.t(42+i*290, 613, a, 18, an='start')
    return f
def componentes():
    f = Fig(620)
    def g(x, y, w, h, t, c=N): f.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#fff" stroke="{c}" stroke-width="2" stroke-dasharray="9 6"/>'); f.t(x+16, y+24, t, 20, c, 'start', 700)
    f.caja(6, 180, 150, 100, 'Cliente', f=N, tx='#fff', sz=21, gr=700)
    g(196, 60, 256, 420, 'Entrada'); f.caja(216, 110, 216, 90, 'Página web/con el formulario'); f.caja(216, 230, 216, 100, 'Servidor: guarda/la solicitud con/código y hora'); f.caja(216, 360, 216, 90, 'Avisos al equipo')
    g(500, 60, 690, 420, 'Memoria y trabajo diario', C); f.t(600, 28, 'El servidor, la bóveda y los agentes corren en la misma computadora. El servicio de IA es externo.', 19, G)
    f.caja(524, 110, 250, 210, 'Bóveda en Obsidian//fichas e historia/solicitudes/propuestas y plantillas', f='#F6E7D7', b=C, sz=19); f.caja(524, 356, 250, 94, 'Contactos: carpeta/aparte, la IA no la lee', f='#F8DEDC', b=R)
    f.caja(866, 110, 300, 210, 'Oficina de agentes//Concordia, Natalia, Clemencia,/Lucía, Sofía, Amalia, Fidelia,/Constancia, Prudencia y Eulalia', f=N, tx='#fff', sz=20); f.caja(866, 356, 300, 94, 'Dirección (3 a 5 personas)/pregunta, revisa y aprueba', f=C, tx='#fff', b=C)
    f.caja(866, 516, 300, 80, 'Servicio de IA: recibe/códigos, no nombres', f='#fff', b=G); f.caja(216, 516, 216, 80, 'Registro verificable/con huellas', f='#E2EFE5', b=N); f.caja(524, 516, 250, 80, 'Copias de respaldo en/otro disco y fuera', f='#fff', b=C)
    f.fl((156, 230), (178, 230), (178, 155), (213, 155)); f.fl((324, 200), (324, 227)); f.fl((324, 330), (324, 357)); f.fl((432, 265), (521, 265))
    f.fl((250, 330), (250, 345), (208, 345), (208, 540), (213, 540)); f.fl((774, 190), (863, 190)); f.fl((866, 240), (777, 240)); f.fl((1016, 356), (1016, 323)); f.fl((432, 405), (478, 405), (478, 496), (840, 496), (840, 405), (863, 405))
    f.fl((1166, 280), (1182, 280), (1182, 556), (1169, 556)); f.fl((649, 480), (649, 513), c=C); return f
def recorrido():
    f = Fig(330); w = 178
    for i, (a, b, h) in enumerate([('1. Página', 'el cliente llena/el formulario', 'HTML y/JavaScript'), ('2. Servidor', 'código, hora/y huella', 'Node.js y/PostgreSQL'), ('3. Aviso', 'alguien la toma y/queda a cargo', 'Slack'), ('4. Bóveda', 'ficha del cliente,/sin sus contactos', 'Python y/Obsidian'), ('5. Agentes', 'propuesta sin/precios', 'Python y/Claude'), ('6. Dirección', 'aprueba o/devuelve', 'Oficina de/agentes')]):
        x = 6+i*202; u = i == 5; f.caja(x, 20, w, 140, '', f=C if u else N, b=C); f.t(x+w/2, 56, a, 21, '#fff', b=700); f.t(x+w/2, 110, b, 19, '#fff')
        f.caja(x, 178, w, 76, h, f='#F6E7D7', b=C, sz=19)
        if i: f.fl((x-24, 90), (x-4, 90), c=C)
    f.t(6, 292, 'Arriba, qué pasa en cada paso. Abajo, la herramienta que lo hace. Después de aprobar, una persona envía la propuesta.', 19, G, 'start'); return f
def candados():
    f = Fig(300); w = 178
    for i, a in enumerate(['1. La persona/escribe un/pedido', '2. Concordia/lo entiende/y lo reparte', '3. El agente usa/solo sus tareas/permitidas', '4. Se revisa que/no haya datos/ni precios', '5. El agente/propone una/respuesta', '6. Una persona/la revisa y/la aprueba']):
        x = 6+i*202; u = i in (0, 5); f.caja(x, 20, w, 130, a, f=C if u else N, tx='#fff', b=C)
        if i: f.fl((x-24, 85), (x-4, 85), c=C)
    for i, a in ((1, 'Candado 1: la tarea/Si no le toca,/la deriva'), (2, 'Candado 2: la lista/La cierra el programa,/no la IA'), (3, 'Candado 3: la revisión/Antes y después/de usar la IA')):
        x = 6+i*202+w/2; f.fl((x, 152), (x, 178), punta=False, c=C); f.t(x, 218, a, 18)
    f.t(600, 280, 'Queda anotado qué agente trabajó y qué tipo de pedido fue, sin copiar el texto.', 18, G); return f
def datos():
    f = Fig(520); f.caja(6, 170, 176, 110, 'Cliente/llena el formulario/y da su permiso', f=N, tx='#fff', b=C); f.caja(248, 170, 176, 110, 'Servidor/separa los datos/y pone un código', f=N, tx='#fff', b=C)
    f.caja(530, 30, 240, 104, 'Carpeta de contactos/nombre, teléfono y/correo, sin IA', f='#F8DEDC', b=R); f.caja(530, 316, 240, 104, 'Bóveda/código, qué pide,/estado y propuestas', f='#F6E7D7', b=C); f.caja(960, 316, 234, 104, 'Servicio de IA/propone rubros/y preguntas', f='#fff', b=G); f.caja(960, 30, 234, 104, 'Dirección/consulta, revisa/y aprueba', f=C, tx='#fff', b=C)
    f.fl((182, 225), (245, 225)); f.fl((424, 225), (478, 225), (478, 82), (527, 82)); f.fl((478, 225), (478, 368), (527, 368)); f.fl((770, 350), (957, 350)); f.fl((957, 394), (773, 394)); f.fl((770, 82), (957, 82)); f.fl((650, 316), (650, 225), (1040, 225), (1040, 137))
    for x, y, n in ((478, 225, 1), (864, 350, 2), (864, 225, 3), (1160, 225, 4)): f.pt(x, y, n, N)
    f.fl((1160, 316), (1160, 243), punta=False, d=True, c=C); f.fl((1160, 208), (1160, 137), d=True, c=C)
    for i, a in enumerate(['1  Separa los contactos y limpia el texto', '2  Si halla un dato personal, no lo envía', '3  Se abre solo en esa computadora', '4  Una persona aprueba antes de enviar']): f.t(10+(i % 2)*600, 462+(i//2)*34, a, 19, G, 'start')
    return f
def dospaginas():
    f = Fig(720)
    for y, h, a, c in ((10, 470, 'Oficina central (dirección)', L), (500, 170, 'Atención al cliente (001, 002, 003)', '#F6E7D7')): f.o.append(f'<rect x="230" y="{y}" width="964" height="{h}" rx="12" fill="{c}"/>'); f.t(248, y+26, a, 19, G, 'start', 700)
    k = dict(f='#fff', b=N)
    f.caja(6, 80, 176, 90, 'Cliente/llena el formulario', f=N, tx='#fff'); f.caja(262, 80, 190, 90, 'Natalia/recibe al cliente', **k); f.caja(540, 80, 250, 90, 'Concordia, jefa central/reparte y junta el reporte', f=N, tx='#fff'); f.caja(960, 80, 210, 90, 'Gerencia/lee y encarga', f=C, tx='#fff', b=C)
    f.caja(540, 226, 250, 90, 'Ayudantes temporales/una tarea cada uno', **k); f.caja(540, 372, 250, 90, 'Bóveda/notas con su fuente', f='#F6E7D7', b=C); f.caja(262, 372, 190, 90, 'Clemencia/recibe al personal', **k)
    f.caja(540, 550, 250, 96, 'Encargado 001/habla con el cliente y/anota lo que dijo', **k); f.caja(6, 550, 176, 96, 'Cliente/pregunta o pide/un cambio', f=N, tx='#fff')
    f.fl((182, 125), (258, 125)); f.fl((452, 112), (536, 112)); f.fl((790, 112), (956, 112)); f.t(873, 94, 'reporte', 18); f.fl((665, 170), (665, 222)); f.fl((665, 316), (665, 368))
    f.fl((1130, 170), (1130, 580), (794, 580)); f.t(970, 562, 'caso con lo necesario', 18); f.fl((540, 622), (186, 622)); f.fl((182, 580), (536, 580), c=C)
    f.fl((700, 550), (700, 490), (357, 490), (357, 466), c=C); f.fl((452, 417), (496, 417), (496, 146), (536, 146), c=C); f.t(380, 350, 'lo que dijo', 18, C)
    f.fl((790, 417), (850, 417), (850, 622), (794, 622), c=C); f.t(864, 440, 'si la bóveda lo sabe', 18, C, 'start'); f.fl((790, 148), (956, 148), c=C); f.t(873, 170, 'si no, decide', 18, C)
    f.t(6, 700, 'Azul: la ida del caso. Naranja: la vuelta, cuando el cliente responde.', 19, G, 'start'); return f
F = dict(dospaginas=dospaginas, asis=asis, tobe1=tobe1, tobe2=tobe2, tobe3=tobe3, casosuso=casosuso, modelo=modelo, componentes=componentes, recorrido=recorrido, candados=candados, datos=datos)
if __name__ == '__main__':
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'figuras')
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe')
        for n in sys.argv[1:] or F:
            f = F[n](); g = b.new_page(viewport={'width': W, 'height': f.h}, device_scale_factor=2)
            mk = ''.join(f'<marker id="{i}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for i, c in (('a', N), ('c', C)))
            g.set_content(f'<body style="margin:0;background:#fff"><svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{f.h}" font-family="Lato, Segoe UI"><defs>{mk}</defs>{"".join(f.o)}</svg>'); g.wait_for_timeout(250); g.screenshot(path=os.path.join(d, n+'.png')); print(n)
