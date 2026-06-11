# -*- coding: utf-8 -*-
"""Gera ilustrações SVG, products.js, páginas HTML e arquivos de SEO."""
import os, json, html

ROOT = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.join(ROOT, "img")
JS = os.path.join(ROOT, "js")
os.makedirs(IMG, exist_ok=True)

BASE_URL = "https://www.arwenantunes.com.br"   # troque pelo seu domínio
DARK = "#3B2A1D"

# ----------------------------------------------------------------------------
#  PALETA / dados de produtos
# ----------------------------------------------------------------------------
PRODUCTS = [
 # AMIGURUMIS
 dict(id="ursinho-mel", name="Ursinho Mel", cat="amigurumi", catLabel="Amigurumi",
      price=89.90, shape="bear", main="#C28E5E", belly="#EAD6BC", tag="Mais amado",
      desc="Ursinho macio cor de mel, feito ponto a ponto.",
      long="O abraço favorito da casa: feito à mão em fio antialérgico, com olhinhos de segurança e enchimento siliconado. Perfeito para presentear bebês e adultos."),
 dict(id="coelhinha-lua", name="Coelhinha Lua", cat="amigurumi", catLabel="Amigurumi",
      price=79.90, shape="bunny", main="#E0CDB1", belly="#F3E8D8",
      desc="Coelhinha delicada de orelhas longas.",
      long="Orelhinhas compridas, focinho bordado e um quê de sonho. Feita em algodão macio, do tamanho ideal para colo de bebê."),
 dict(id="raposinha-canela", name="Raposinha Canela", cat="amigurumi", catLabel="Amigurumi",
      price=95.00, shape="fox", main="#BC7242", belly="#F4E8D6", tag="Novo",
      desc="Raposinha esperta em tom canela.",
      long="A queridinha do ateliê: tons de canela e creme, rabinho fofo e carinha curiosa. Cada ponto feito com muito carinho."),
 dict(id="gatinho-biscoito", name="Gatinho Biscoito", cat="amigurumi", catLabel="Amigurumi",
      price=84.90, shape="cat", main="#CBA06A", belly="#EFE0C6",
      desc="Gatinho dengoso cor de biscoito.",
      long="Orelhinhas pontudas e olhar manhoso. Feito em fio premium, com acabamento impecável e muito aconchego."),
 dict(id="elefantinho-nuvem", name="Elefantinho Nuvem", cat="amigurumi", catLabel="Amigurumi",
      price=99.90, shape="elephant", main="#AC9A88", belly="#E8DDD0",
      desc="Elefantinho de orelhas enormes e fofas.",
      long="Orelhas grandes pra colecionar carinhos e uma tromba irresistível. O companheiro perfeito pro quartinho do bebê."),
 dict(id="ursinha-rosa", name="Ursinha Rosa", cat="amigurumi", catLabel="Amigurumi",
      price=92.00, shape="bear", main="#D2A18C", belly="#F1DBD1",
      desc="Ursinha em rosa empoeirado delicado.",
      long="Toda delicadeza em rosa empoeirado, com lacinho opcional. Feita à mão, fio por fio, para durar gerações."),
 # SAPATOS
 dict(id="sapatinho-trancado", name="Sapatinho Trançado", cat="sapato", catLabel="Sapatinho",
      price=59.90, shape="shoe", deco="strap", main="#B98A5E", sole="#7A5A3C", inside="#6F4E37",
      tag="Mais amado", desc="Sapatinho de bebê com trança e tira.",
      long="Sapatinho de bebê em ponto trançado, com tira e botãozinho. Disponível em vários tamanhos (RN ao 12 meses) e cores sob encomenda."),
 dict(id="botinha-aconchego", name="Botinha Aconchego", cat="sapato", catLabel="Sapatinho",
      price=69.90, shape="shoe", deco="button", main="#9C7350", sole="#6A4C33", inside="#5C3F2C",
      desc="Botinha quentinha de cano alto.",
      long="Para os dias frios: botinha de cano alto, bem quentinha, com punho dobrado em crochê. Um charme nos pezinhos."),
 dict(id="sapatilha-laco", name="Sapatilha Laço", cat="sapato", catLabel="Sapatinho",
      price=54.90, shape="shoe", deco="bow", main="#E0CDB1", sole="#A98A66", inside="#8C6849",
      desc="Sapatilha leve com laço delicado.",
      long="Sapatilha leve com laço delicado na frente. Perfeita para ocasiões especiais e ensaios newborn."),
 dict(id="tenis-pompom", name="Tênis Pompom", cat="sapato", catLabel="Sapatinho",
      price=64.90, shape="shoe", deco="pompom", main="#C2A98E", sole="#7A5A3C", inside="#6F4E37",
      desc="Tênis fofo com pompom na ponta.",
      long="Estilo tênis com cadarço de crochê e um pompom irresistível. Conforto e fofura para os primeiros passinhos."),
 dict(id="sandalinha-margarida", name="Sandalinha Margarida", cat="sapato", catLabel="Sapatinho",
      price=49.90, shape="shoe", deco="flower", main="#E7D6BE", sole="#B08A63", inside="#8C6849",
      tag="Novo", desc="Sandalinha de verão com margaridinha.",
      long="Sandalinha fresquinha para o verão, com uma margaridinha aplicada à mão. Leveza e delicadeza para os dias quentes."),
 # LEMBRANÇAS
 dict(id="chaveiro-coracao", name="Chaveiro Coração", cat="lembranca", catLabel="Lembrança",
      price=19.90, shape="heart", main="#C98B7E",
      desc="Coraçãozinho de crochê com argola.",
      long="Coraçãozinho de crochê com argola metálica. Lembrança perfeita para casamentos, chás e datas especiais. Peça quantidades sob encomenda."),
 dict(id="mini-ursinho", name="Mini Ursinho Lembrança", cat="lembranca", catLabel="Lembrança",
      price=24.90, shape="bear", main="#C28E5E", belly="#EAD6BC", tag="Mais amado",
      desc="Mini ursinho para mimar convidados.",
      long="Versão miniatura do nosso ursinho, ideal como lembrancinha de maternidade e chá de bebê. Encante seus convidados."),
 dict(id="florzinha-ima", name="Florzinha Ímã", cat="lembranca", catLabel="Lembrança",
      price=14.90, shape="flower", main="#D9A38C",
      desc="Florzinha com ímã para a geladeira.",
      long="Florzinha de crochê com ímã na parte de trás. Um mimo colorido e útil para alegrar a geladeira de quem você ama."),
 dict(id="sache-perfumado", name="Sachê Perfumado", cat="lembranca", catLabel="Lembrança",
      price=22.90, shape="sachet", main="#D8C3A5",
      desc="Sachê de crochê com aroma suave.",
      long="Almofadinha de crochê com sachê perfumado por dentro. Perfuma gavetas e armários com um toque artesanal e acolhedor."),
 dict(id="marca-pagina", name="Marca-página Trança", cat="lembranca", catLabel="Lembrança",
      price=17.90, shape="bookmark", main="#B98A5E",
      desc="Marca-página trançado com coração.",
      long="Para os apaixonados por leitura: marca-página em ponto trançado com coraçãozinho e tassel. Lembrança delicada e cheia de afeto."),
 dict(id="kit-maternidade", name="Kit Maternidade (10 un.)", cat="lembranca", catLabel="Lembrança",
      price=180.00, shape="heart", main="#E0B6A6", tag="Novo",
      desc="Kit com 10 lembrancinhas combinando.",
      long="Kit com 10 lembrancinhas combinando, ideal para maternidade e chá de bebê. Personalizamos cores e cartãozinho com o nome do bebê."),
]

CATS = {
 "amigurumi": dict(label="Amigurumis", slug="amigurumis",
    lead="Bichinhos fofos feitos ponto a ponto, em fios macios e cores delicadas. Cada um ganha vida com horas de carinho.",
    icon="ursinho-mel"),
 "sapato": dict(label="Sapatos", slug="sapatos",
    lead="Sapatinhos de bebê em crochê: macios, leves e cheios de charme. Conforto artesanal para os primeiros passinhos.",
    icon="sapatinho-trancado"),
 "lembranca": dict(label="Lembranças", slug="lembrancas",
    lead="Mimos e lembrancinhas que cabem na palma da mão e no coração. Perfeitos para presentear e marcar momentos especiais.",
    icon="chaveiro-coracao"),
}

def money(n):
    s = "{:,.2f}".format(n).replace(",", "X").replace(".", ",").replace("X", ".")
    return "R$ " + s

# ----------------------------------------------------------------------------
#  ILUSTRAÇÕES SVG
# ----------------------------------------------------------------------------
def svg(inner, vb=200):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" role="img">'
            '%s</svg>') % (vb, vb, inner)

def shadow():
    return '<ellipse cx="100" cy="187" rx="54" ry="9" fill="#4A3728" opacity=".12"/>'

def face(cx, cy, s=1.0, blush="#E59C8E", mouth=True):
    ex = int(16*s); ey = int(2*s); r = max(4, int(6*s))
    out = []
    for sign in (-1, 1):
        x = cx + sign*ex
        out.append('<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (x, cy-ey, r, DARK))
        out.append('<circle cx="%d" cy="%d" r="%d" fill="#fff" opacity=".85"/>' % (x-int(2*s), cy-ey-int(2*s), max(1,int(2*s))))
    out.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s"/>' % (cx, cy+int(10*s), max(3,int(5*s)), max(2,int(3.5*s)), DARK))
    if mouth:
        m = int(12*s)
        out.append('<path d="M%d %d Q%d %d %d %d" fill="none" stroke="%s" stroke-width="%d" stroke-linecap="round"/>'
                   % (cx, cy+int(12*s), cx-int(7*s), cy+int(22*s), cx-int(13*s), cy+int(15*s), DARK, max(2,int(2.4*s))))
        out.append('<path d="M%d %d Q%d %d %d %d" fill="none" stroke="%s" stroke-width="%d" stroke-linecap="round"/>'
                   % (cx, cy+int(12*s), cx+int(7*s), cy+int(22*s), cx+int(13*s), cy+int(15*s), DARK, max(2,int(2.4*s))))
    bx = int(22*s)
    for sign in (-1, 1):
        out.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" opacity=".7"/>'
                   % (cx+sign*bx, cy+int(9*s), max(4,int(7*s)), max(3,int(4.5*s)), blush))
    return "".join(out)

def amigurumi_body(main, belly):
    return ("".join([
        '<ellipse cx="84" cy="174" rx="15" ry="11" fill="%s"/>' % main,
        '<ellipse cx="116" cy="174" rx="15" ry="11" fill="%s"/>' % main,
        '<ellipse cx="60" cy="138" rx="12" ry="18" fill="%s" transform="rotate(-16 60 138)"/>' % main,
        '<ellipse cx="140" cy="138" rx="12" ry="18" fill="%s" transform="rotate(16 140 138)"/>' % main,
        '<ellipse cx="100" cy="150" rx="41" ry="37" fill="%s"/>' % main,
        '<ellipse cx="100" cy="156" rx="26" ry="25" fill="%s"/>' % belly,
        '<ellipse cx="86" cy="140" rx="9" ry="13" fill="#fff" opacity=".16"/>',
    ]))

def head(main, hl=True):
    out = '<circle cx="100" cy="84" r="46" fill="%s"/>' % main
    if hl:
        out += '<ellipse cx="84" cy="68" rx="11" ry="16" fill="#fff" opacity=".18"/>'
    return out

def bear(main, belly, **k):
    ears = ""
    for x in (66, 134):
        ears += '<circle cx="%d" cy="42" r="16" fill="%s"/>' % (x, main)
        ears += '<circle cx="%d" cy="44" r="8" fill="%s"/>' % (x, belly)
    return svg(shadow() + amigurumi_body(main, belly) + ears + head(main)
               + '<ellipse cx="100" cy="92" rx="20" ry="16" fill="%s"/>' % belly
               + face(100, 80))

def bunny(main, belly, **k):
    ears = ""
    for x, rot in ((80, -12), (120, 12)):
        ears += '<ellipse cx="%d" cy="34" rx="11" ry="30" fill="%s" transform="rotate(%d %d 34)"/>' % (x, main, rot, x)
        ears += '<ellipse cx="%d" cy="36" rx="5" ry="20" fill="#E7C3BB" transform="rotate(%d %d 36)"/>' % (x, rot, x)
    return svg(shadow() + amigurumi_body(main, belly) + ears + head(main)
               + '<ellipse cx="100" cy="92" rx="18" ry="14" fill="%s"/>' % belly
               + face(100, 80))

def cat(main, belly, **k):
    ears = ('<polygon points="56,44 72,8 90,46" fill="%s"/><polygon points="64,42 73,20 82,44" fill="%s"/>'
            '<polygon points="144,44 128,8 110,46" fill="%s"/><polygon points="136,42 127,20 118,44" fill="%s"/>'
            ) % (main, belly, main, belly)
    wh = ('<path d="M100 96 q-22 2 -28 -6" stroke="%s" stroke-width="2" fill="none" opacity=".5"/>'
          '<path d="M100 96 q22 2 28 -6" stroke="%s" stroke-width="2" fill="none" opacity=".5"/>') % (DARK, DARK)
    return svg(shadow() + amigurumi_body(main, belly) + ears + head(main)
               + '<ellipse cx="100" cy="92" rx="18" ry="13" fill="%s"/>' % belly
               + face(100, 80) + wh)

def fox(main, belly, **k):
    ears = ('<polygon points="54,46 70,8 90,48" fill="%s"/><polygon points="62,44 71,22 80,46" fill="%s"/>'
            '<polygon points="146,46 130,8 110,48" fill="%s"/><polygon points="138,44 129,22 120,46" fill="%s"/>'
            ) % (main, DARK, main, DARK)
    muzzle = ('<path d="M100 70 L78 104 Q100 120 122 104 Z" fill="%s"/>' % belly)
    return svg(shadow() + amigurumi_body(main, belly) + ears + head(main) + muzzle
               + face(100, 80) )

def elephant(main, belly, **k):
    big_ears = ""
    for x in (54, 146):
        big_ears += '<circle cx="%d" cy="80" r="30" fill="%s"/>' % (x, main)
        big_ears += '<circle cx="%d" cy="82" r="20" fill="%s" opacity=".75"/>' % (x, belly)
    trunk = ('<path d="M100 92 C96 122 86 132 92 148" fill="none" stroke="%s" '
             'stroke-width="16" stroke-linecap="round"/>'
             '<circle cx="92" cy="148" r="7" fill="%s"/>') % (main, main)
    eyes = ('<circle cx="84" cy="82" r="6" fill="%s"/><circle cx="116" cy="82" r="6" fill="%s"/>'
            '<circle cx="82" cy="80" r="2" fill="#fff"/><circle cx="114" cy="80" r="2" fill="#fff"/>'
            '<ellipse cx="74" cy="96" rx="7" ry="4" fill="#E59C8E" opacity=".7"/>'
            '<ellipse cx="126" cy="96" rx="7" ry="4" fill="#E59C8E" opacity=".7"/>') % (DARK, DARK)
    return svg(shadow() + amigurumi_body(main, belly) + big_ears + head(main) + trunk + eyes)

def deco_markup(deco, main):
    if deco == "bow":
        return ('<g transform="translate(70 116)"><path d="M0 0 L-16 -10 L-16 10 Z" fill="#C98B7E"/>'
                '<path d="M0 0 L16 -10 L16 10 Z" fill="#C98B7E"/><circle cx="0" cy="0" r="6" fill="#B5746A"/></g>')
    if deco == "flower":
        p = '<g transform="translate(70 114)">'
        for i in range(5):
            import math
            a = i*72*math.pi/180
            x = round(10*math.cos(a),1); y = round(10*math.sin(a),1)
            p += '<circle cx="%s" cy="%s" r="7" fill="#F0E6D6"/>' % (x, y)
        p += '<circle cx="0" cy="0" r="6" fill="#C9A66B"/></g>'
        return p
    if deco == "pompom":
        return ('<circle cx="70" cy="112" r="12" fill="#F3E8D8"/>'
                '<circle cx="70" cy="112" r="12" fill="none" stroke="#D9C4A9" stroke-width="2" stroke-dasharray="3 3"/>')
    if deco == "button":
        return ('<circle cx="120" cy="118" r="7" fill="#EAD6BC"/>'
                '<circle cx="120" cy="118" r="2" fill="%s"/>' % DARK)
    # strap default
    return ('<path d="M96 112 Q120 104 142 118" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/>'
            '<circle cx="142" cy="118" r="6" fill="#EAD6BC"/>') % main

def shoe(main, sole="#7A5A3C", inside="#6F4E37", deco="strap", belly="#EAD6BC", **k):
    body = ('<path d="M40 150 C40 110 70 96 104 96 C150 96 172 120 172 150 Z" fill="%s"/>' % main)
    toe = '<ellipse cx="68" cy="138" rx="28" ry="20" fill="%s" opacity=".55"/>' % belly
    opening = ('<ellipse cx="120" cy="104" rx="32" ry="15" fill="%s"/>' % inside
               + '<ellipse cx="120" cy="104" rx="32" ry="15" fill="none" stroke="%s" stroke-width="5"/>' % main)
    # cuff scallop (crochet trim) along the front of the opening
    scal = ""
    for i in range(6):
        scal += '<circle cx="%d" cy="116" r="6" fill="%s"/>' % (92 + i*12, belly)
    sole_m = ('<rect x="32" y="150" width="146" height="16" rx="8" fill="%s"/>' % sole)
    stitch = '<path d="M52 150 C52 118 76 106 104 106" fill="none" stroke="#fff" stroke-width="2" opacity=".25"/>'
    return svg(shadow() + body + toe + opening + scal + sole_m + stitch + deco_markup(deco, main))

def heart(main, **k):
    path = ("M100 166 C44 126 40 78 76 66 C94 60 100 78 100 86 "
            "C100 78 106 60 124 66 C160 78 156 126 100 166 Z")
    ring = ('<path d="M100 52 q0 -10 0 -10" stroke="#C9A66B" stroke-width="3" fill="none"/>'
            '<circle cx="100" cy="46" r="9" fill="none" stroke="#C9A66B" stroke-width="4"/>')
    stitch = ('<path d="M100 150 C58 118 56 82 80 74 C92 70 100 82 100 88" fill="none" '
              'stroke="#fff" stroke-width="2.4" stroke-dasharray="4 5" opacity=".5" stroke-linecap="round"/>')
    return svg(shadow() + ring + '<path d="%s" fill="%s"/>' % (path, main) + stitch
               + '<ellipse cx="78" cy="92" rx="9" ry="6" fill="#fff" opacity=".18"/>')

def flower(main, **k):
    import math
    petals = ""
    for i in range(6):
        a = i*60*math.pi/180
        x = round(100+34*math.cos(a),1); y = round(102+34*math.sin(a),1)
        petals += '<ellipse cx="%s" cy="%s" rx="20" ry="26" fill="%s" transform="rotate(%d %s %s)"/>' % (
            x, y, main, i*60, x, y)
    leaf = '<ellipse cx="150" cy="150" rx="10" ry="18" fill="#9CA877" transform="rotate(40 150 150)"/>'
    return svg(shadow() + leaf + petals + '<circle cx="100" cy="102" r="22" fill="#C9A66B"/>'
               + '<circle cx="100" cy="102" r="22" fill="none" stroke="#B7903F" stroke-width="2" stroke-dasharray="3 4"/>')

def sachet(main, **k):
    body = '<rect x="48" y="52" width="104" height="104" rx="28" fill="%s"/>' % main
    scal = ""
    import math
    cx, cy, R = 100, 104, 58
    for i in range(20):
        a = i*18*math.pi/180
        x = round(cx+R*math.cos(a),1); y = round(cy+R*math.sin(a),1)
        scal += '<circle cx="%s" cy="%s" r="6" fill="%s"/>' % (x, y, main)
    border = '<rect x="58" y="62" width="84" height="84" rx="20" fill="none" stroke="#fff" stroke-width="2.4" stroke-dasharray="4 5" opacity=".5"/>'
    loop = '<path d="M100 52 C100 34 116 34 116 48" fill="none" stroke="#C9A66B" stroke-width="4"/>'
    sprig = ('<path d="M100 104 q0 -22 0 -30" stroke="#9CA877" stroke-width="3" fill="none"/>'
             '<circle cx="100" cy="74" r="4" fill="#B7A0C9"/><circle cx="93" cy="82" r="4" fill="#B7A0C9"/>'
             '<circle cx="107" cy="82" r="4" fill="#B7A0C9"/>')
    return svg(loop + scal + body + border + sprig)

def bookmark(main, **k):
    body = '<rect x="78" y="44" width="44" height="116" rx="16" fill="%s"/>' % main
    h = '<path d="M100 40 C92 30 78 32 80 44 C81 50 92 56 100 62 C108 56 119 50 120 44 C122 32 108 30 100 40 Z" fill="#C98B7E"/>'
    border = '<rect x="84" y="50" width="32" height="104" rx="10" fill="none" stroke="#fff" stroke-width="2.2" stroke-dasharray="4 5" opacity=".5"/>'
    tassel = ''
    for i in range(5):
        tassel += '<path d="M%d 160 q0 16 0 22" stroke="%s" stroke-width="3" fill="none" stroke-linecap="round"/>' % (88+i*6, main)
    knot = '<circle cx="100" cy="160" r="6" fill="#7A5A3C"/>'
    return svg(shadow() + body + h + border + knot + tassel)

def yarnball(c1, c2):
    strands = ""
    for d in [
        "M62 84 C92 70 120 78 140 110", "M58 110 C90 96 130 104 150 130",
        "M64 132 C96 122 128 132 146 150", "M80 64 C70 96 78 128 104 150",
        "M120 62 C112 96 122 130 146 120"]:
        strands += '<path d="%s" fill="none" stroke="%s" stroke-width="3" opacity=".55" stroke-linecap="round"/>' % (d, c2)
    loose = '<path d="M150 120 C172 124 176 100 162 96" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % c1
    return svg('<ellipse cx="100" cy="170" rx="40" ry="7" fill="#4A3728" opacity=".12"/>'
               + '<circle cx="104" cy="106" r="48" fill="%s"/>' % c1
               + strands + loose
               + '<ellipse cx="86" cy="90" rx="12" ry="16" fill="#fff" opacity=".18"/>')

def logo_mark():
    return svg('<circle cx="100" cy="104" r="58" fill="#B68A63"/>'
               '<path d="M52 96 C84 80 120 88 146 120" stroke="#8C6849" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
               '<path d="M50 122 C86 108 128 116 150 140" stroke="#8C6849" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
               '<path d="M82 56 C70 96 80 132 110 152" stroke="#8C6849" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>'
               '<path d="M100 84 C95 78 86 79 87 87 C88 92 96 96 100 100 C104 96 112 92 113 87 C114 79 105 78 100 84 Z" fill="#C98B7E"/>'
               '<ellipse cx="84" cy="86" rx="12" ry="16" fill="#fff" opacity=".2"/>', vb=200)

SHAPES = dict(bear=bear, bunny=bunny, cat=cat, fox=fox, elephant=elephant,
              shoe=shoe, heart=heart, flower=flower, sachet=sachet, bookmark=bookmark)

def write(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

# --- gera SVGs de produtos
for p in PRODUCTS:
    fn = SHAPES[p["shape"]]
    markup = fn(main=p.get("main"), belly=p.get("belly", "#EAD6BC"),
                sole=p.get("sole", "#7A5A3C"), inside=p.get("inside", "#6F4E37"),
                deco=p.get("deco", "strap"))
    write(os.path.join(IMG, p["id"] + ".svg"), markup)
    p["img"] = "img/%s.svg" % p["id"]

# --- decorativos
write(os.path.join(IMG, "yarn.svg"), yarnball("#C9A98A", "#8C6849"))
write(os.path.join(IMG, "yarn-rose.svg"), yarnball("#D9A38C", "#B5746A"))
write(os.path.join(IMG, "yarn-cream.svg"), yarnball("#E0CDB1", "#B68A63"))
write(os.path.join(IMG, "yarn-coffee.svg"), yarnball("#A9805A", "#6F4E37"))
write(os.path.join(IMG, "favicon.svg"), logo_mark())
write(os.path.join(IMG, "logo.svg"), logo_mark())

# --- imagem OG (1200x630) via Pillow, se disponível
try:
    from PIL import Image, ImageDraw, ImageFont
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), "#F4EADB")
    d = ImageDraw.Draw(im)
    for i in range(H):
        t = i/H
        r = int(244+(111-244)*t*0.12); g = int(234+(78-234)*t*0.12); b = int(219+(55-219)*t*0.12)
        d.line([(0, i), (W, i)], fill=(r, g, b))
    d.ellipse([880, 150, 1140, 410], fill="#B68A63")
    d.ellipse([905, 185, 950, 235], fill="#FFFFFF")
    fb = fs = fsmall = None
    for serif, italic, sans in (
        ("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        (r"C:\Windows\Fonts\georgia.ttf", r"C:\Windows\Fonts\georgiai.ttf",
         r"C:\Windows\Fonts\arial.ttf"),
    ):
        try:
            fb = ImageFont.truetype(serif, 96)
            fs = ImageFont.truetype(italic, 44)
            fsmall = ImageFont.truetype(sans, 30)
            break
        except Exception:
            continue
    if fb is None:
        fb = fs = fsmall = ImageFont.load_default()
    d.text((90, 210), "Arwen Antunes", font=fb, fill="#6F4E37")
    d.text((96, 330), "Ateliê de crochê • feito à mão", font=fs, fill="#B5746A")
    d.text((96, 410), "Amigurumis · Sapatinhos · Lembranças", font=fsmall, fill="#8C6849")
    im.save(os.path.join(IMG, "og-cover.png"), "PNG")
    OG = "img/og-cover.png"

    # apple-touch-icon 180x180 — iOS ignora favicon SVG
    ic = Image.new("RGB", (180, 180), "#F4EADB")
    di = ImageDraw.Draw(ic)
    di.ellipse([30, 30, 150, 150], fill="#B68A63")
    di.arc([40, 40, 140, 140], 200, 340, fill="#8C6849", width=6)
    di.arc([40, 52, 140, 152], 170, 310, fill="#8C6849", width=6)
    di.ellipse([56, 58, 86, 88], fill="#FFFFFF")
    ic.save(os.path.join(IMG, "apple-touch-icon.png"), "PNG")
except Exception as e:
    OG = "img/logo.svg"
    print("OG png não gerada (%s) — usando logo.svg" % e)

# --- products.js (fonte única p/ o carrinho e quick-view)
client = [dict(id=p["id"], name=p["name"], price=p["price"], img=p["img"],
               desc=p["desc"], long=p["long"], catLabel=p["catLabel"]) for p in PRODUCTS]
write(os.path.join(JS, "products.js"),
      "/* Gerado automaticamente — dados das peças */\nwindow.PRODUCTS = "
      + json.dumps(client, ensure_ascii=False, indent=1) + ";\n")

# --- tabela de preços usada pelo servidor (api/criar-preferencia.js):
#     o preço NUNCA vem do navegador, sempre desta tabela.
os.makedirs(os.path.join(ROOT, "api"), exist_ok=True)
precos = {p["id"]: {"title": p["name"], "price": p["price"]} for p in PRODUCTS}
write(os.path.join(ROOT, "api", "precos.json"),
      json.dumps(precos, ensure_ascii=False, indent=1) + "\n")

print("SVGs + products.js + api/precos.json OK (%d peças)" % len(PRODUCTS))

# ============================================================================
#  PÁGINAS HTML + SEO
# ============================================================================
import datetime
esc = html.escape
TODAY = datetime.date.today().isoformat()

# --- ícones (inline SVG) ---
IC = dict(
 bag='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2 3 6v13a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2V6l-3-4Z"/><path d="M3 6h18"/><path d="M16 10a4 4 0 0 1-8 0"/></svg>',
 plus='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M12 5v14M5 12h14"/></svg>',
 card='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"><rect x="2.5" y="5" width="19" height="14" rx="2.5"/><path d="M2.5 9.5h19"/><path d="M6 14.5h4"/></svg>',
 eye='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/></svg>',
 arrow='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 heart='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 21S4 14.6 4 8.9A4.4 4.4 0 0 1 12 6a4.4 4.4 0 0 1 8 2.9C20 14.6 12 21 12 21Z"/></svg>',
 spool='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><circle cx="12" cy="12" r="9"/><path d="M5.5 9h13M5.5 15h13"/><circle cx="12" cy="12" r="2.4" fill="currentColor" stroke="none"/></svg>',
 truck='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"><path d="M3 6h11v9H3z"/><path d="M14 9h4l3 3v3h-7z"/><circle cx="7.5" cy="18" r="1.8"/><circle cx="17" cy="18" r="1.8"/></svg>',
 spark='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2.5l1.9 5.6L19.5 10l-5.6 1.9L12 17.5l-1.9-5.6L4.5 10l5.6-1.9z"/></svg>',
 wa='<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2 22l5.25-1.38a9.9 9.9 0 0 0 4.79 1.21c5.46 0 9.91-4.45 9.91-9.91C21.95 6.45 17.5 2 12.04 2m0 18.15c-1.53 0-3.03-.41-4.34-1.18l-.31-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.35c0-4.54 3.7-8.23 8.24-8.23 2.2 0 4.27.86 5.82 2.42a8.18 8.18 0 0 1 2.41 5.82c0 4.54-3.7 8.23-8.24 8.23m4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.12-.17.25-.64.81-.79.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.51.11-.11.25-.29.37-.43.12-.14.17-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.48c-.17 0-.43.06-.66.31-.23.25-.87.85-.87 2.07s.89 2.4 1.01 2.56c.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.68-1.18.21-.58.21-1.07.14-1.18-.06-.11-.22-.17-.47-.29"/></svg>',
 ig='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none"/></svg>',
 mail='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 7 8.5 6 8.5-6"/></svg>',
 x='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.1" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>',
)

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
 '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
 '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,500&family=Parisienne&family=Quicksand:wght@400;500;600;700&display=swap" rel="stylesheet">')

NAV = [("index.html", "Início"), ("amigurumis.html", "Amigurumis"),
       ("sapatos.html", "Sapatos"), ("lembrancas.html", "Lembranças"),
       ("sobre.html", "Sobre"), ("contato.html", "Contato")]

def doc_head(title, desc, slug, jsonld, robots="index, follow"):
    canonical = BASE_URL + ("/" if slug == "index.html" else "/" + slug)
    og = BASE_URL + "/" + OG
    return ('<!DOCTYPE html>\n<html lang="pt-BR">\n<head>\n'
        '<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<script>document.documentElement.classList.add("js");</script>\n'
        f'<title>{esc(title)}</title>\n<meta name="description" content="{esc(desc)}">\n'
        '<meta name="keywords" content="crochê, amigurumi, amigurumis, sapatinho de bebê em crochê, lembrancinhas de maternidade, crochê artesanal, feito à mão, Arwen Antunes">\n'
        f'<meta name="author" content="Arwen Antunes">\n<meta name="robots" content="{robots}">\n'
        '<meta name="theme-color" content="#6F4E37">\n'
        f'<link rel="canonical" href="{canonical}">\n'
        '<meta property="og:type" content="website">\n<meta property="og:locale" content="pt_BR">\n'
        '<meta property="og:site_name" content="Arwen Antunes">\n'
        f'<meta property="og:title" content="{esc(title)}">\n'
        f'<meta property="og:description" content="{esc(desc)}">\n'
        f'<meta property="og:url" content="{canonical}">\n'
        f'<meta property="og:image" content="{og}">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        f'<meta name="twitter:title" content="{esc(title)}">\n'
        f'<meta name="twitter:description" content="{esc(desc)}">\n'
        f'<meta name="twitter:image" content="{og}">\n'
        '<link rel="icon" type="image/svg+xml" href="img/favicon.svg">\n'
        '<link rel="apple-touch-icon" href="img/apple-touch-icon.png">\n'
        '<link rel="manifest" href="site.webmanifest">\n'
        f'{FONTS}\n<link rel="stylesheet" href="css/style.css">\n'
        f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>\n'
        '</head>\n<body>\n<a class="skip-link" href="#main">Pular para o conteúdo</a>\n')

def header(active):
    links = ""
    for href, label in NAV:
        cur = ' aria-current="page"' if href == active else ''
        links += f'<a href="{href}"{cur}>{label}</a>'
    return ('<header class="site-header">\n'
        '<nav class="nav container" aria-label="Navegação principal">\n'
        '<a class="brand" href="index.html" aria-label="Arwen Antunes — Ateliê de crochê, página inicial">'
        '<img class="brand__mark" src="img/logo.svg" alt="" width="42" height="42">'
        '<span><span class="brand__name">Arwen<span>&nbsp;Antunes</span></span>'
        '<span class="brand__tag">ateliê de crochê</span></span></a>\n'
        f'<div class="menu" id="menu">{links}</div>\n'
        '<div class="nav__actions">'
        f'<button class="cart-btn" type="button" data-open-cart aria-label="Abrir carrinho de compras">{IC["bag"]}'
        '<span class="cart-count" id="cartCount" aria-hidden="true">0</span></button>'
        '<button class="nav-toggle" type="button" aria-label="Abrir menu" aria-expanded="false" aria-controls="menu"><span></span></button>'
        '</div>\n</nav>\n</header>\n')

def drawer_and_dialogs():
    return (
    '<div class="overlay" id="cartOverlay" data-close-cart></div>\n'
    '<aside class="drawer" id="cartDrawer" role="dialog" aria-label="Carrinho de compras" aria-hidden="true">'
    f'<div class="drawer__head"><h2>Seu carrinho</h2><button class="drawer__close" type="button" data-close-cart aria-label="Fechar carrinho">{IC["x"]}</button></div>'
    '<div class="drawer__body" id="cartItems"></div>'
    '<div class="drawer__foot" id="cartCheckoutWrap" style="display:none">'
    '<div class="cart-totals"><span class="label">Total</span><span class="total" id="cartTotal">R$ 0,00</span></div>'
    '<div class="checkout">'
    f'<button class="btn btn--block btn--lg btn--pay" type="button" data-checkout-mp>{IC["card"]}<span>Pagar com cartão ou PIX</span></button>'
    f'<button class="btn btn--block btn--ghost btn--wa" type="button" data-checkout-wa>{IC["wa"]}<span>Pedir pelo WhatsApp</span></button>'
    '</div>'
    '<div class="pay-methods" aria-hidden="true"><span>PIX</span><span>Visa</span><span>Master</span><span>Elo</span><span>Boleto</span></div>'
    '<p class="pay-note">Pagamento seguro via <strong>Mercado Pago</strong>. Ou pague no PIX: '
    '<strong class="js-pix-key"></strong> <button type="button" data-copy-pix class="link-btn">copiar</button> 💛</p>'
    '</div></aside>\n'
    # modal quick view
    '<div class="modal" id="quickModal" role="dialog" aria-modal="true" aria-labelledby="qmName" aria-hidden="true">'
    '<div class="modal__backdrop" data-close-modal></div>'
    f'<div class="modal__card"><button class="modal__close" type="button" data-close-modal aria-label="Fechar">{IC["x"]}</button>'
    '<div class="modal__art"><img id="qmArt" src="" alt=""></div>'
    '<div class="modal__body"><span class="card__cat" id="qmCat"></span>'
    '<h2 class="mt-0" id="qmName"></h2><p id="qmDesc"></p>'
    '<div class="card__foot" style="margin-top:22px"><span class="card__price" id="qmPrice"></span>'
    f'<button class="btn" type="button" id="qmAdd" data-add="">{IC["bag"]}&nbsp;Adicionar</button></div>'
    '</div></div></div>\n'
    '<div class="toast-wrap" id="toastWrap" aria-live="polite" aria-atomic="true"></div>\n')

def footer():
    cols = ""
    for href, label in NAV[1:4]:
        cols += f'<li><a href="{href}">{label}</a></li>'
    return ('<footer class="site-footer">\n<div class="container">\n<div class="footer-grid">\n'
        '<div class="footer-brand footer">'
        '<span class="brand__name" style="font-size:2rem">Arwen Antunes</span>'
        '<p>Ateliê de crochê feito à mão, com fios macios e muito carinho. Amigurumis, sapatinhos e lembranças que viram memória afetiva.</p>'
        f'<div class="socials"><a class="js-wa" href="#" aria-label="WhatsApp">{IC["wa"]}</a>'
        f'<a class="js-ig" href="#" aria-label="Instagram">{IC["ig"]}</a>'
        f'<a class="js-email" href="#" aria-label="E-mail">{IC["mail"]}</a></div>'
        '</div>\n'
        f'<div class="footer"><h4>Coleções</h4><ul>{cols}</ul></div>\n'
        '<div class="footer"><h4>Ateliê</h4><ul>'
        '<li><a href="sobre.html">Sobre a Arwen</a></li>'
        '<li><a href="contato.html">Contato</a></li>'
        '<li><a href="contato.html">Encomendas</a></li>'
        '<li><a href="#" data-open-cart>Meu carrinho</a></li></ul></div>\n'
        '<div class="footer"><h4>Atendimento</h4><ul>'
        f'<li><a class="js-wa" href="#">WhatsApp&nbsp;·&nbsp;<span class="js-wa-text"></span></a></li>'
        f'<li><a class="js-ig" href="#"><span class="js-ig-text">@arwen.antunes</span></a></li>'
        f'<li><a class="js-email" href="#"><span class="js-email-text"></span></a></li>'
        '<li>Enviamos para todo o Brasil 💛</li></ul></div>\n'
        '</div>\n<div class="footer-bottom">'
        f'<span>© <span id="year">2026</span> Arwen Antunes · Ateliê de crochê</span>'
        '<span>Feito à mão, com <span class="heart">♥</span>, ponto por ponto</span>'
        '</div>\n</div>\n</footer>\n')

SCRIPTS = ('<script src="js/config.js"></script>\n<script src="js/products.js"></script>\n'
           '<script src="js/cart.js"></script>\n<script src="js/main.js"></script>\n</body>\n</html>')

def page(title, desc, slug, jsonld, body, active, robots="index, follow"):
    return (doc_head(title, desc, slug, jsonld, robots) + header(active)
            + '<main id="main">\n' + body + '\n</main>\n'
            + footer() + drawer_and_dialogs() + SCRIPTS)

def product_card(p):
    tag = ""
    if p.get("tag"):
        cls = "card__tag card__tag--gold" if p["tag"] == "Novo" else "card__tag"
        tag = f'<span class="{cls}">{esc(p["tag"])}</span>'
    alt = f'{p["name"]} — {p["catLabel"].lower()} de crochê feito à mão'
    return (f'<article class="card reveal" data-cat="{p["cat"]}">'
        '<div class="card__media">' + tag +
        f'<img src="{p["img"]}" alt="{esc(alt)}" loading="lazy" width="320" height="320">'
        '<div class="card__quick">'
        f'<button class="card__icon-btn" type="button" data-quickview="{p["id"]}" aria-label="Espiar {esc(p["name"])}">{IC["eye"]}</button>'
        f'<button class="card__icon-btn" type="button" data-add="{p["id"]}" aria-label="Adicionar {esc(p["name"])} ao carrinho">{IC["plus"]}</button>'
        '</div></div>'
        '<div class="card__body">'
        f'<span class="card__cat">{esc(p["catLabel"])}</span>'
        f'<h3 class="card__name">{esc(p["name"])}</h3>'
        f'<p class="card__desc">{esc(p["desc"])}</p>'
        '<div class="card__foot">'
        f'<span class="card__price">{money(p["price"])}</span>'
        f'<button class="add-btn" type="button" data-add="{p["id"]}" aria-label="Adicionar {esc(p["name"])} ao carrinho">{IC["bag"]}<span>Adicionar</span></button>'
        '</div></div></article>')

def grid(items):
    return '<div class="products">' + "".join(product_card(p) for p in items) + '</div>'

# ---- JSON-LD helpers ----
ORG = {"@type": ["Store", "Organization"], "@id": BASE_URL + "/#org", "name": "Arwen Antunes",
    "alternateName": "Arwen Antunes Ateliê de Crochê", "url": BASE_URL + "/",
    "image": BASE_URL + "/" + OG, "logo": BASE_URL + "/img/logo.svg",
    "description": "Ateliê de crochê artesanal: amigurumis, sapatinhos de bebê e lembrancinhas feitos à mão.",
    "email": "contato@arwenantunes.com.br", "areaServed": "BR", "priceRange": "R$$",
    "sameAs": ["https://instagram.com/arwen.antunes"],
    "address": {"@type": "PostalAddress", "addressCountry": "BR", "addressRegion": "SP"}}
WEBSITE = {"@type": "WebSite", "@id": BASE_URL + "/#website", "url": BASE_URL + "/",
    "name": "Arwen Antunes", "inLanguage": "pt-BR", "publisher": {"@id": BASE_URL + "/#org"}}

def breadcrumb(trail):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n,
         "item": BASE_URL + "/" + u} for i, (n, u) in enumerate(trail)]}

def item_list(items, page_url):
    el = []
    for i, p in enumerate(items):
        el.append({"@type": "ListItem", "position": i + 1, "item": {
            "@type": "Product", "name": p["name"], "image": BASE_URL + "/" + p["img"],
            "description": p["desc"], "category": p["catLabel"], "brand": {"@type": "Brand", "name": "Arwen Antunes"},
            "offers": {"@type": "Offer", "price": ("%.2f" % p["price"]), "priceCurrency": "BRL",
                       "availability": "https://schema.org/InStock", "url": page_url}}})
    return {"@type": "ItemList", "name": "Peças de crochê", "itemListElement": el}

def graph(*nodes):
    return {"@context": "https://schema.org", "@graph": list(nodes)}

# ----------------------------------------------------------------------------
#  Conteúdo das páginas
# ----------------------------------------------------------------------------
def cat_card(cinfo):
    icon = next(p for p in PRODUCTS if p["id"] == cinfo["icon"])
    short = cinfo["lead"].split(".")[0] + "."
    return (f'<a class="cat-card reveal" href="{cinfo["slug"]}.html">'
        f'<div class="cat-card__art"><img src="{icon["img"]}" alt="{esc(cinfo["label"])} de crochê"></div>'
        f'<div class="cat-card__body"><h3>{cinfo["label"]}</h3><p>{esc(short)}</p>'
        f'<span class="cat-card__link">Ver {cinfo["label"].lower()} {IC["arrow"]}</span></div></a>')

def value(icon, t, d):
    return (f'<div class="value reveal"><div class="value__icon">{IC[icon]}</div>'
            f'<h3>{t}</h3><p>{d}</p></div>')

# Depoimentos: quando houver avaliações REAIS de clientes, recrie a seção
# "Cantinho dos recados" aqui (nunca publique depoimentos inventados).

def byp(pid):
    return next(p for p in PRODUCTS if p["id"] == pid)

WA_HERO = "Olá, Arwen! 🧶 Vim pelo site e gostaria de encomendar uma peça."
WA_CTA = "Olá, Arwen! 💛 Quero encomendar algo personalizado. Pode me ajudar?"

# ---------- HOME ----------
featured = [byp(i) for i in ("ursinho-mel", "coelhinha-lua", "sapatinho-trancado",
                             "sandalinha-margarida", "chaveiro-coracao", "mini-ursinho")]

home_body = (
 '<section class="hero container" data-parallax-scope>\n<div class="hero__grid">\n'
 '<div class="reveal"><span class="eyebrow">feito à mão com amor</span>'
 '<h1 class="hero__title">Crochê que vira <span class="script">carinho</span></h1>'
 '<p class="hero__lead">Amigurumis, sapatinhos e lembranças criados ponto a ponto por Arwen Antunes — '
 'em fios macios, tons aconchegantes e muito afeto.</p>'
 '<div class="hero__cta"><a class="btn btn--lg" href="amigurumis.html">Ver coleção</a>'
 f'<a class="btn btn--ghost btn--lg js-wa" href="#" data-msg="{esc(WA_HERO)}">Encomendar no WhatsApp</a></div>'
 f'<div class="hero__trust"><div>{IC["heart"]} 100% feito à mão</div>'
 f'<div>{IC["spool"]} Fios antialérgicos</div>'
 f'<div>{IC["truck"]} Enviamos pro Brasil</div></div></div>\n'
 '<div class="hero__stage"><div class="hero__halo"></div>'
 '<img class="hero__hero-img" src="img/ursinho-mel.svg" alt="Ursinho de amigurumi cor de mel feito à mão por Arwen Antunes">'
 '<div class="float float--1" data-depth="28"><img src="img/yarn.svg" alt=""></div>'
 '<div class="float float--2" data-depth="18"><img src="img/yarn-rose.svg" alt=""></div>'
 '<div class="float float--3" data-depth="36"><img src="img/yarn-cream.svg" alt=""></div>'
 '<div class="float float--4" data-depth="22"><img src="img/chaveiro-coracao.svg" alt=""></div>'
 '</div>\n</div>\n</section>\n'
 # categorias
 '<section class="section section--soft"><div class="container">'
 '<div class="text-center reveal"><span class="eyebrow">nossas coleções</span>'
 '<h2 class="section-title stitch-underline">Escolha por categoria</h2></div>'
 '<div class="cat-grid" style="margin-top:54px">'
 + "".join(cat_card(CATS[c]) for c in ("amigurumi", "sapato", "lembranca")) +
 '</div></div></section>\n'
 # destaques
 '<section class="section"><div class="container">'
 '<div class="text-center reveal"><span class="eyebrow">queridinhas</span>'
 '<h2 class="section-title stitch-underline">Peças mais amadas</h2>'
 '<p class="section-lead" style="margin-top:20px">Uma seleção fofa pra você se apaixonar. '
 'Toque em uma peça para ver os detalhes ou já adicione ao carrinho.</p></div>'
 '<div style="margin-top:48px">' + grid(featured) + '</div>'
 '<div class="text-center" style="margin-top:42px"><a class="btn" href="amigurumis.html">Ver todas as peças</a></div>'
 '</div></section>\n'
 '<div class="container"><div class="divider-dots"></div></div>\n'
 # valores
 '<section class="section section--soft"><div class="container">'
 '<div class="text-center reveal"><span class="eyebrow">por que escolher o ateliê</span>'
 '<h2 class="section-title stitch-underline">Feito com calma e cuidado</h2></div>'
 '<div class="values" style="margin-top:54px">'
 + value("heart", "Feito à mão", "Cada peça é única, criada ponto a ponto, sem pressa e com muito amor.")
 + value("spool", "Fios de qualidade", "Fios macios e antialérgicos, seguros para bebês e cheios de toque aconchegante.")
 + value("spark", "Personalizado", "Escolha cores, tamanhos e temas. Criamos a peça do jeitinho que você sonhou.")
 + value("truck", "Entrega Brasil", "Embalamos com carinho e enviamos para todo o país com todo o cuidado.")
 + '</div></div></section>\n'
 # sobre teaser
 '<section class="section"><div class="container about-grid">'
 '<div class="about-art reveal"><img src="img/coelhinha-lua.svg" alt="Coelhinha de amigurumi feita à mão"></div>'
 '<div class="about-text reveal"><span class="eyebrow">o ateliê</span>'
 '<h2 class="section-title">Cada ponto conta uma história</h2>'
 '<p>O Arwen Antunes nasceu do encontro entre o gosto por fios e o desejo de transformar '
 'novelos em afeto. Aqui, cada amigurumi, sapatinho e lembrança é feito à mão, com calma e atenção aos detalhes.</p>'
 '<p>Acreditamos no feito à mão como um gesto de carinho — daqueles que duram e viram memória.</p>'
 '<a class="btn btn--ghost" href="sobre.html">Conheça a Arwen</a></div>'
 '</div></section>\n'
 # CTA
 '<section class="section"><div class="container"><div class="cta-band reveal">'
 '<span class="eyebrow" style="color:#E7C3BB">encomendas abertas</span>'
 '<h2>Vamos criar algo só seu?</h2>'
 '<p>Personalizo cores, tamanhos e temas para deixar a sua peça com a sua cara. '
 'Chame no WhatsApp e vamos tirar a ideia do papel — ou melhor, do novelo. 🧶</p>'
 f'<a class="btn btn--gold btn--lg js-wa" href="#" data-msg="{esc(WA_CTA)}">Falar no WhatsApp</a>'
 '</div></div></section>\n')

home_ld = graph(ORG, WEBSITE)
write(os.path.join(ROOT, "index.html"),
      page("Arwen Antunes | Ateliê de Crochê — Amigurumis, Sapatinhos e Lembranças",
           "Amigurumis, sapatinhos de bebê e lembrancinhas de crochê feitos à mão por Arwen Antunes. "
           "Peças delicadas, personalizadas e com envio para todo o Brasil.",
           "index.html", home_ld, home_body, "index.html"))

# ---------- PÁGINAS DE CATEGORIA ----------
def category_page(catkey):
    c = CATS[catkey]
    items = [p for p in PRODUCTS if p["cat"] == catkey]
    slug = c["slug"] + ".html"
    url = BASE_URL + "/" + slug
    body = (
     '<section class="page-hero container">'
     '<nav class="crumbs" style="justify-content:center" aria-label="Trilha de navegação">'
     f'<a href="index.html">Início</a><span>/</span> {c["label"]}</nav>'
     f'<h1 class="section-title" style="margin-top:16px">{c["label"]} '
     '<span class="script" style="font-size:.55em">de crochê</span></h1>'
     f'<p>{esc(c["lead"])}</p></section>\n'
     '<section class="section" style="padding-top:8px"><div class="container">'
     f'<p class="text-center reveal" style="margin-bottom:34px"><span class="tag-soft">{len(items)} peças feitas à mão</span></p>'
     + grid(items) +
     '<div class="cta-band reveal" style="margin-top:70px">'
     '<span class="eyebrow" style="color:#E7C3BB">não achou o que queria?</span>'
     f'<h2>Encomende a sua {c["label"][:-1].lower()} dos sonhos</h2>'
     '<p>Faço peças sob medida, com a cor e o tema que você quiser. É só chamar no WhatsApp 💛</p>'
     f'<a class="btn btn--gold btn--lg js-wa" href="#" data-msg="{esc(WA_CTA)}">Encomendar agora</a>'
     '</div></div></section>\n')
    ld = graph(ORG, WEBSITE,
               breadcrumb([("Início", ""), (c["label"], slug)]),
               {"@type": "CollectionPage", "name": c["label"] + " de crochê",
                "description": c["lead"], "url": url, "isPartOf": {"@id": BASE_URL + "/#website"},
                "about": {"@id": BASE_URL + "/#org"}},
               item_list(items, url))
    title = f'{c["label"]} de Crochê Feitos à Mão | Arwen Antunes'
    desc = c["lead"][:155]
    write(os.path.join(ROOT, slug), page(title, desc, slug, ld, body, slug))

for ck in ("amigurumi", "sapato", "lembranca"):
    category_page(ck)

# ---------- SOBRE ----------
def step(num, t, d):
    return (f'<div class="value reveal"><div class="value__icon" style="font-family:var(--font-serif);font-size:1.5rem;font-weight:700">{num}</div>'
            f'<h3>{t}</h3><p>{d}</p></div>')

sobre_body = (
 '<section class="page-hero container">'
 '<nav class="crumbs" style="justify-content:center"><a href="index.html">Início</a><span>/</span> Sobre</nav>'
 '<span class="eyebrow" style="margin-top:14px">prazer, somos o ateliê</span>'
 '<h1 class="section-title" style="margin-top:10px">Sobre a Arwen</h1>'
 '<p>Um cantinho onde novelos viram abraços e a pressa não é bem-vinda.</p></section>\n'
 '<section class="section" style="padding-top:10px"><div class="container about-grid">'
 '<div class="about-art reveal"><img src="img/raposinha-canela.svg" alt="Raposinha de amigurumi feita à mão"></div>'
 '<div class="about-text reveal">'
 '<h2 class="section-title">Feito à mão, feito com o coração</h2>'
 '<p>O <strong>Arwen Antunes</strong> é um ateliê de crochê movido por uma ideia simples: '
 'transformar fios em afeto. Tudo começou com um novelo, uma agulha e a vontade de criar coisas que abraçam.</p>'
 '<p>Hoje, cada amigurumi, sapatinho e lembrança nasce aqui, ponto a ponto, sem pressa. '
 'Escolhemos fios macios e seguros, pensamos nos detalhes e caprichamos no acabamento — porque '
 'acreditamos que o feito à mão carrega um carinho que máquina nenhuma alcança.</p>'
 '<p>Se você procura uma peça única, delicada e cheia de história, você chegou no lugar certo.</p>'
 '<p class="signature">Arwen</p></div>'
 '</div></section>\n'
 '<section class="section section--soft"><div class="container">'
 '<div class="text-center reveal"><span class="eyebrow">do novelo ao abraço</span>'
 '<h2 class="section-title stitch-underline">Como nasce cada peça</h2></div>'
 '<div class="values" style="margin-top:54px">'
 + step("1", "Conversa", "A gente conversa sobre a sua ideia: cor, tamanho, tema e a quem se destina.")
 + step("2", "Escolha dos fios", "Selecionamos fios macios e antialérgicos, na paleta perfeita pra sua peça.")
 + step("3", "Feito à mão", "Ponto a ponto, com calma e atenção, a peça ganha vida e personalidade.")
 + step("4", "Vai com carinho", "Embalamos com todo o cuidado e enviamos para a sua casa, pronta pra abraçar.")
 + '</div></div></section>\n'
 '<section class="section"><div class="container"><div class="cta-band reveal">'
 '<span class="eyebrow" style="color:#E7C3BB">bora criar?</span>'
 '<h2>Sua próxima peça favorita começa com um oi</h2>'
 '<p>Me conta o que você imaginou e vamos criar juntos algo cheio de significado.</p>'
 f'<a class="btn btn--gold btn--lg js-wa" href="#" data-msg="{esc(WA_CTA)}">Falar com a Arwen</a>'
 '</div></div></section>\n')
sobre_ld = graph(ORG, WEBSITE, breadcrumb([("Início", ""), ("Sobre", "sobre.html")]),
                 {"@type": "AboutPage", "name": "Sobre a Arwen", "url": BASE_URL + "/sobre.html",
                  "isPartOf": {"@id": BASE_URL + "/#website"}})
write(os.path.join(ROOT, "sobre.html"),
      page("Sobre o Ateliê | Arwen Antunes — Crochê Feito à Mão",
           "Conheça o ateliê Arwen Antunes: crochê artesanal feito à mão com fios macios e muito carinho. "
           "Amigurumis, sapatinhos e lembranças únicas.", "sobre.html", sobre_ld, sobre_body, "sobre.html"))

# ---------- CONTATO ----------
contato_body = (
 '<section class="page-hero container">'
 '<nav class="crumbs" style="justify-content:center"><a href="index.html">Início</a><span>/</span> Contato</nav>'
 '<span class="eyebrow" style="margin-top:14px">vamos conversar</span>'
 '<h1 class="section-title" style="margin-top:10px">Fale com o ateliê</h1>'
 '<p>Encomendas, dúvidas ou só um oi carinhoso — a gente adora conversar. Responda como preferir.</p></section>\n'
 '<section class="section" style="padding-top:10px"><div class="container contact-grid">'
 # form
 '<form class="reveal" id="contactForm" novalidate>'
 '<div class="field"><label for="nome">Seu nome</label>'
 '<input id="nome" name="nome" type="text" autocomplete="name" placeholder="Como podemos te chamar?" required></div>'
 '<div class="field"><label for="email">Seu e-mail (opcional)</label>'
 '<input id="email" name="email" type="email" autocomplete="email" placeholder="voce@email.com"></div>'
 '<div class="field"><label for="assunto">Assunto</label>'
 '<select id="assunto" name="assunto"><option>Encomenda personalizada</option>'
 '<option>Dúvida sobre uma peça</option><option>Lembrancinhas / kits</option>'
 '<option>Parceria</option><option>Outro</option></select></div>'
 '<div class="field"><label for="mensagem">Mensagem</label>'
 '<textarea id="mensagem" name="mensagem" placeholder="Conta pra gente o que você imaginou 💛" required></textarea></div>'
 f'<button class="btn btn--lg" type="submit">{IC["wa"]}&nbsp;Enviar pelo WhatsApp</button>'
 '<button class="btn btn--ghost btn--lg" type="button" data-send-email style="margin-left:10px">Enviar por e-mail</button>'
 '</form>\n'
 # aside
 '<aside class="contact-aside reveal">'
 '<h3 style="margin-bottom:6px">Atendimento</h3>'
 '<p style="margin-bottom:16px">Respondemos de segunda a sábado, com todo o carinho.</p>'
 '<ul class="contact-list">'
 f'<li><span class="ic">{IC["wa"]}</span><a class="js-wa" href="#"><b>WhatsApp</b><span class="js-wa-text"></span></a></li>'
 f'<li><span class="ic">{IC["ig"]}</span><a class="js-ig" href="#"><b>Instagram</b><span class="js-ig-text">@arwen.antunes</span></a></li>'
 f'<li><span class="ic">{IC["mail"]}</span><a class="js-email" href="#"><b>E-mail</b><span class="js-email-text"></span></a></li>'
 '</ul>'
 '<div style="margin-top:22px;padding:18px;border-radius:16px;background:var(--cream-2);border:1px dashed var(--line)">'
 '<b style="color:var(--cocoa)">Pagamento</b>'
 '<p style="margin-top:6px">Aceitamos <strong>PIX</strong> (chave <strong class="js-pix-key"></strong>) e combinamos tudo pelo WhatsApp. Envios para todo o Brasil.</p></div>'
 f'<div class="socials"><a class="js-wa" href="#" aria-label="WhatsApp">{IC["wa"]}</a>'
 f'<a class="js-ig" href="#" aria-label="Instagram">{IC["ig"]}</a>'
 f'<a class="js-email" href="#" aria-label="E-mail">{IC["mail"]}</a></div>'
 '</aside>\n'
 '</div></section>\n')
contato_ld = graph(ORG, WEBSITE, breadcrumb([("Início", ""), ("Contato", "contato.html")]),
                   {"@type": "ContactPage", "name": "Contato", "url": BASE_URL + "/contato.html",
                    "isPartOf": {"@id": BASE_URL + "/#website"}})
write(os.path.join(ROOT, "contato.html"),
      page("Contato e Encomendas | Arwen Antunes",
           "Fale com o ateliê Arwen Antunes pelo WhatsApp, Instagram ou e-mail. "
           "Encomendas personalizadas de crochê com envio para todo o Brasil.",
           "contato.html", contato_ld, contato_body, "contato.html"))

# ----------------------------------------------------------------------------
#  SEO técnico: sitemap, robots, manifest
# ----------------------------------------------------------------------------
# ---------- OBRIGADO (pos-pagamento) ----------
obrigado_body = (
 '<section class="container"><div class="thanks reveal">'
 '<img src="img/yarn-rose.svg" alt="Novelo de lã cor de rosa">'
 '<span class="eyebrow" style="justify-content:center">pedido recebido</span>'
 '<h1 class="section-title" style="margin-top:10px">Obrigada de coração! 💛</h1>'
 '<p>Recebemos o seu pedido e logo entramos em contato para combinar os detalhes do envio. Cada peça é feita à mão, com muito carinho, só pra você.</p>'
 '<a class="btn btn--lg" href="index.html">Voltar para a loja</a>'
 '</div></section>'
 '<script>window.addEventListener("load",function(){try{localStorage.removeItem("arwen_cart_v1");}catch(e){}var b=document.getElementById("cartCount");if(b){b.textContent="0";b.classList.remove("is-visible");}});</script>')
write(os.path.join(ROOT, "obrigado.html"), page("Pedido recebido | Arwen Antunes", "Recebemos o seu pedido com todo o carinho. Obrigada!", "obrigado.html", graph(ORG, WEBSITE), obrigado_body, "index.html", "noindex, follow"))

# ---------- 404 ----------
nf_body = (
 '<section class="container"><div class="thanks reveal">'
 '<img src="img/yarn.svg" alt="Novelo de lã">'
 '<span class="eyebrow" style="justify-content:center">erro 404</span>'
 '<h1 class="section-title" style="margin-top:10px">Ops, esse fio se perdeu…</h1>'
 '<p>A página que você procurou não existe ou mudou de lugar. '
 'Mas o ateliê continua aberto — escolha um caminho aí embaixo. 💛</p>'
 '<div class="hero__cta" style="justify-content:center">'
 '<a class="btn btn--lg" href="index.html">Voltar ao início</a>'
 '<a class="btn btn--ghost btn--lg" href="amigurumis.html">Ver as peças</a></div>'
 '</div></section>')
write(os.path.join(ROOT, "404.html"), page("Página não encontrada | Arwen Antunes",
      "Essa página não existe. Volte para a loja de crochê Arwen Antunes.",
      "404.html", graph(ORG, WEBSITE), nf_body, None, "noindex, follow"))

pages_seo = [("", "1.0"), ("amigurumis.html", "0.9"), ("sapatos.html", "0.9"),
             ("lembrancas.html", "0.9"), ("sobre.html", "0.6"), ("contato.html", "0.6")]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for slug, pr in pages_seo:
    sm.append("  <url><loc>%s/%s</loc><lastmod>%s</lastmod>"
              "<changefreq>weekly</changefreq><priority>%s</priority></url>"
              % (BASE_URL, slug, TODAY, pr))
sm.append("</urlset>")
write(os.path.join(ROOT, "sitemap.xml"), "\n".join(sm))

write(os.path.join(ROOT, "robots.txt"),
      "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % BASE_URL)

manifest = {"name": "Arwen Antunes — Ateliê de Crochê", "short_name": "Arwen Antunes",
    "description": "Amigurumis, sapatinhos e lembranças de crochê feitos à mão.",
    "start_url": "/index.html", "display": "standalone",
    "background_color": "#FAF4EC", "theme_color": "#6F4E37", "lang": "pt-BR",
    "icons": [{"src": "img/favicon.svg", "sizes": "any", "type": "image/svg+xml", "purpose": "any"},
              {"src": "img/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"},
              {"src": "img/og-cover.png", "sizes": "1200x630", "type": "image/png"}]}
write(os.path.join(ROOT, "site.webmanifest"), json.dumps(manifest, ensure_ascii=False, indent=2))

print("Paginas + SEO gerados:", ROOT)
