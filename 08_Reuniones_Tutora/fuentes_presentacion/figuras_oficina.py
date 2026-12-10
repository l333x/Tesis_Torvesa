# Figuras SVG de la oficina de agentes (10-dic-2026). Las usan la presentación v0.6 y el documento para Diego.
INK,INK2,MUTE,PAPER,SAND,LINE,COP,BRI,SAGE,SKY,WH,GOLD="#1B2430","#3A4452","#6B7280","#F5F1E8","#E8DDC8","#D6CBB5","#B5652B","#9C3D27","#4E7A5A","#3F6585","#FFFDF8","#E3A35F"
SPR=["..hhhh..",".hhhhhh.",".hssssh.",".sesses.",".ssssss.","..ssss..",".cccccc.","cccccccc","scccccc s".replace(" ",""),"sccccccs",".pppppp.",".pp..pp."]
def persona(x,y,u,pelo,piel,ropa):
    col={"h":pelo,"s":piel,"e":INK,"c":ropa,"p":INK2}
    return "".join(f'<rect x="{x+i*u}" y="{y+j*u}" width="{u+.15}" height="{u+.15}" fill="{col[c]}"/>' for j,f in enumerate(SPR) for i,c in enumerate(f) if c in col)
AG=[("Sofía","Recepción","¿Qué necesitas? Yo te llevo",SAGE,"#3b2a20","#E0B08A","Base"),
    ("Juan","Cotizaciones","Hago los borradores",COP,"#1f1a17","#C98F66","Base"),
    ("Elena","Historial de clientes","Busco en la bóveda",SKY,"#7a4a24","#F0C8A4","Base"),
    ("Marco","Reportes","Cuántas, cuándo y por qué",GOLD,"#2b2b2b","#B97F58","Base"),
    ("Fabián","Facturas","Reviso y cruzo datos","#7B6A8C","#4a3020","#E0B08A","Ampliación"),
    ("Carla","Órdenes de compra","Pedido, orden y entrega","#5B7F83","#201510","#C98F66","Ampliación")]
def oficina(W=864,H=330):
    cw,ch=W/3,H/2; o=[f'<svg viewBox="0 0 {W} {H}" width="100%" font-family="Source Sans 3" shape-rendering="crispEdges">']
    for k,(n,rol,fr,col,pe,pi,tipo) in enumerate(AG):
        x,y=(k%3)*cw+4,(k//3)*ch+4; w,h=cw-8,ch-8; ext=tipo!="Base"
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{SAND}" stroke="{INK}" stroke-width="2" {"stroke-dasharray=\"7 5\"" if ext else ""}/>')
        o.append(f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="{h*.42}" fill="{WH}"/>')
        fy=y+h*.42
        for a in range(6):
            for b in range(3):
                if (a+b)%2==0: o.append(f'<rect x="{x+1+a*(w-2)/6}" y="{fy+b*(h*.58-1)/3}" width="{(w-2)/6}" height="{(h*.58-1)/3}" fill="#DFD2B8"/>')
        o.append(f'<rect x="{x+1}" y="{y+1}" width="{w-2}" height="24" fill="{col}"/>')
        o.append(f'<text x="{x+10}" y="{y+18}" font-family="Archivo" font-weight="700" font-size="14" fill="#fff">{n} · {rol}</text>')
        o.append(persona(x+34,y+46,5.2,pe,pi,col))
        dy=y+h-46
        o.append(f'<rect x="{x+18}" y="{dy}" width="110" height="10" fill="#8A5A34"/><rect x="{x+24}" y="{dy+10}" width="8" height="26" fill="#6E4527"/><rect x="{x+114}" y="{dy+10}" width="8" height="26" fill="#6E4527"/>')
        o.append(f'<rect x="{x+86}" y="{dy-27}" width="34" height="23" fill="{INK}"/><rect x="{x+89}" y="{dy-24}" width="28" height="17" fill="#A9C4B0"/><rect x="{x+99}" y="{dy-4}" width="8" height="4" fill="{INK}"/>')
        bx=x+138; bw=w-148
        o.append(f'<rect x="{bx}" y="{y+42}" width="{bw}" height="46" fill="{WH}" stroke="{INK}" stroke-width="1.5"/><polygon points="{bx},{y+60} {bx-8},{y+66} {bx},{y+72}" fill="{INK}"/>')
        pal=fr.split(); l1,l2="",""
        for p in pal:
            if len(l1)+len(p)<19 and not l2: l1+=(" " if l1 else "")+p
            else: l2+=(" " if l2 else "")+p
        ty=[y+69] if not l2 else [y+61,y+78]
        for t,yy in zip([l1,l2],ty): o.append(f'<text x="{bx+8}" y="{yy}" font-size="13" fill="{INK}">{t}</text>')
        o.append(f'<text x="{bx}" y="{y+h-14}" font-size="12" font-weight="700" fill="{BRI if ext else SAGE}">{"Solo si se aprueba" if ext else "Dentro del alcance"}</text>')
    return "".join(o)+"</svg>"
def conexion(W=864,H=300):
    o=[f'<svg viewBox="0 0 {W} {H}" width="100%" font-family="Source Sans 3"><defs><marker id="f" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L8 4L0 8z" fill="{INK2}"/></marker></defs>']
    def caja(x,y,w,h,t,s,col,fill=WH):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="{fill}" stroke="{col}" stroke-width="2"/><text x="{x+w/2}" y="{y+24}" text-anchor="middle" font-family="Archivo" font-weight="700" font-size="14" fill="{col}">{t}</text>')
        for i,l in enumerate(s): o.append(f'<text x="{x+w/2}" y="{y+43+i*16}" text-anchor="middle" font-size="12.5" fill="{INK}">{l}</text>')
    def fl(x1,y1,x2,y2,t="",tx=None,ty=None):
        o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{INK2}" stroke-width="2" marker-end="url(#f)"/>')
        if t: o.append(f'<text x="{tx}" y="{ty}" text-anchor="middle" font-size="11.5" fill="{MUTE}">{t}</text>')
    caja(4,20,130,66,"Cliente",["pide su cotización"],INK); caja(190,20,180,66,"1 · Página de Torvesa",["atrae y recibe el pedido"],COP); caja(440,20,180,66,"Registro de solicitudes",["código, hora y estado"],INK)
    fl(134,53,186,53); fl(370,53,436,53,"solo crea",403,44)
    o.append(f'<line x1="4" y1="118" x2="{W-4}" y2="118" stroke="{BRI}" stroke-width="2" stroke-dasharray="8 6"/><text x="4" y="112" font-size="12" font-weight="700" fill="{BRI}">La página pública nunca entra a la bóveda</text>')
    caja(4,160,130,66,"Equipo Torvesa",["entra con su cuenta"],INK); caja(190,140,180,106,"2 · Oficina de agentes",["elige a un agente","o le pregunta a Recepción","ve solo lo de su rol"],SAGE); caja(440,140,180,106,"Agente elegido",["3 candados: tarea,","permisos y revisión","de la respuesta"],SKY); caja(690,140,170,106,"Bóveda en Obsidian",["fichas, plantillas","y cotizaciones","con código, sin nombres"],INK)
    fl(134,193,186,193); fl(370,193,436,193); fl(620,185,686,185,"lee lo suyo",653,177); fl(686,208,624,208); fl(530,86,530,136)
    caja(440,262,420,34,"",[],COP); o.append(f'<text x="650" y="284" text-anchor="middle" font-size="13" font-weight="700" fill="{COP}">La gerencia aprueba antes de que algo salga al cliente</text>'); fl(530,246,530,259)
    return "".join(o)+"</svg>"
