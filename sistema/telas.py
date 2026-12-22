"""Telas do Prumo Hub recriadas com dados fictícios, para os slides do tipo "tela".

Cada função desenha um "módulo" dentro de uma janela clara (estilo navegador).
Nunca usar dados reais de cliente aqui.
"""
from PIL import Image, ImageDraw, ImageFilter

INK = (15, 23, 42)
SUB = (100, 116, 139)
LINE = (226, 232, 240)
BG = (248, 250, 252)
WHITE = (255, 255, 255)
GREEN, GREEN_S = (5, 150, 105), (209, 250, 229)
RED, RED_S = (220, 38, 38), (254, 226, 226)
AMBER, AMBER_S = (217, 119, 6), (254, 243, 199)
BLUE, BLUE_S = (37, 99, 235), (219, 234, 254)
CARD = (15, 42, 29)
CORES = {"verde": (GREEN, GREEN_S), "vermelho": (RED, RED_S), "amarelo": (AMBER, AMBER_S),
         "azul": (BLUE, BLUE_S), "cinza": (SUB, LINE)}


def _sombra(im, box, r=30, forca=110, blur=26, dy=18):
    s = Image.new("RGBA", im.size, (0, 0, 0, 0))
    x0, y0, x1, y1 = box
    ImageDraw.Draw(s).rounded_rectangle([x0, y0 + dy, x1, y1 + dy], radius=r, fill=(0, 0, 0, forca))
    im.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)))


def janela(im, box, caminho, F):
    """Janela clara com barra de navegador. Devolve a área interna (x, y, x1, y1)."""
    x0, y0, x1, y1 = box
    _sombra(im, box)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(box, radius=30, fill=BG)
    d.rounded_rectangle([x0, y0, x1, y0 + 64], radius=30, fill=(232, 237, 234))
    d.rectangle([x0, y0 + 34, x1, y0 + 64], fill=(232, 237, 234))
    for i, c in enumerate([(248, 113, 113), (251, 191, 36), (74, 222, 128)]):
        d.ellipse([x0 + 28 + i * 30, y0 + 23, x0 + 46 + i * 30, y0 + 41], fill=c)
    d.rounded_rectangle([x0 + 140, y0 + 14, x1 - 30, y0 + 50], radius=18, fill=WHITE)
    d.text((x0 + 162, y0 + 18), "hub.prumo.site", font=F("med", 22), fill=SUB)
    d.text((x0 + 36, y0 + 84), caminho, font=F("med", 24), fill=SUB)
    return x0 + 36, y0 + 128, x1 - 36, y1 - 30


def _selo(d, x, y, txt, cor, F, tam=22, cheio=False):
    f = F("bold", tam)
    w = d.textlength(txt, font=f)
    h = tam + 18
    fg, bg = CORES[cor]
    d.rounded_rectangle([x, y, x + w + 32, y + h], radius=h // 2, fill=fg if cheio else bg)
    d.text((x + 16, y + 7), txt, font=f, fill=WHITE if cheio else fg)
    return x + w + 32


def _anel(d, cx, cy, r, pct, cor, F, larg=14, fundo=(255, 255, 255, 40), txt_cor=WHITE, tam=34):
    d.arc([cx - r, cy - r, cx + r, cy + r], 0, 360, fill=fundo, width=larg)
    d.arc([cx - r, cy - r, cx + r, cy + r], -90, -90 + 360 * pct / 100, fill=CORES[cor][0], width=larg)
    f = F("bold", tam)
    t = f"{pct}%"
    d.text((cx - d.textlength(t, font=f) / 2, cy - tam * 0.62), t, font=f, fill=txt_cor)


# ---------- módulos ----------

def indicadores(im, area, dados, F):
    """Dashboard: saudação + grade de indicadores. dados: {saudacao, sub, itens:[{rotulo, valor, cor}]}"""
    x, y, x1, y1 = area
    d = ImageDraw.Draw(im)
    d.text((x, y), dados["saudacao"], font=F("bold", 38), fill=INK)
    d.text((x, y + 52), dados.get("sub", "Resumo da carteira de clientes"), font=F("reg", 26), fill=SUB)
    itens = dados["itens"]
    top = y + 120
    cols = 3 if len(itens) > 4 else 2
    gap = 22
    w = (x1 - x - gap * (cols - 1)) / cols
    linhas_n = -(-len(itens) // cols)
    h = min(185, (y1 - top - gap * (linhas_n - 1)) / linhas_n)
    resto = len(itens) % cols
    for i, it in enumerate(itens):
        linha = i // cols
        ww = w
        if resto and linha == len(itens) // cols:
            ww = (x1 - x - gap * (resto - 1)) / resto
        cx = x + (i % cols) * (ww + gap)
        cy = top + linha * (h + gap)
        w_ = ww
        fg, bg = CORES[it.get("cor", "cinza")]
        d.rounded_rectangle([cx, cy, cx + w_, cy + h], radius=20, fill=WHITE, outline=LINE, width=2)
        d.rounded_rectangle([cx, cy, cx + 10, cy + h], radius=5, fill=fg)
        d.text((cx + 32, cy + 22), it["rotulo"], font=F("med", 23), fill=SUB)
        d.text((cx + 32, cy + 56), str(it["valor"]), font=F("bold", 60), fill=fg if it.get("cor") else INK)


def cartoes(im, area, dados, F):
    """Cartões escuros de propriedade. dados: {itens:[{nome, local, situacao, cor, pct, alertas, processos, licencas}]}"""
    x, y, x1, y1 = area
    d = ImageDraw.Draw(im, "RGBA")
    itens = dados["itens"]
    gap = 22
    h = min(230, (y1 - y - gap * (len(itens) - 1)) / len(itens))
    for i, it in enumerate(itens):
        cy = y + i * (h + gap)
        d.rounded_rectangle([x, cy, x1, cy + h], radius=24, fill=CARD)
        d.text((x + 34, cy + 22), it["nome"], font=F("bold", 36), fill=WHITE)
        sx = _selo(d, x + 34, cy + 76, it["situacao"], it["cor"], F, 22, cheio=True)
        d.text((sx + 18, cy + 80), it["local"], font=F("reg", 24), fill=(180, 205, 190))
        _anel(d, x1 - 104, cy + 84, 60, it["pct"], it["cor"], F)
        d.line([(x + 34, cy + 146), (x1 - 34, cy + 146)], fill=(255, 255, 255, 40), width=2)
        ty = cy + 166
        partes = [f'{it["alertas"]} alerta ativo' if it["alertas"] == 1 else f'{it["alertas"]} alertas ativos', f'{it["processos"]} processo aberto' if it["processos"] == 1
                  else f'{it["processos"]} processos abertos', f'licenças {it["licencas"]} em dia']
        d.text((x + 34, ty), "   ·   ".join(partes), font=F("med", 24), fill=(214, 231, 220))


def termometro(im, area, dados, F):
    """Termômetro de regularidade. dados: {propriedade, pct, nivel, cor, frase, pendencias:[...]}"""
    x, y, x1, y1 = area
    d = ImageDraw.Draw(im, "RGBA")
    d.text((x, y), dados["propriedade"], font=F("bold", 34), fill=INK)
    d.text((x, y + 46), "Relatório de Regularidade Ambiental", font=F("reg", 24), fill=SUB)
    # medidor semicircular
    cx, cy, r = x + 190, y + 300, 160
    segs = [(RED, 0, 40), (AMBER, 40, 70), (GREEN, 70, 100)]
    for cor, a, b in segs:
        d.arc([cx - r, cy - r, cx + r, cy + r], 180 + a * 1.8, 180 + b * 1.8, fill=cor + (60,), width=32)
    cor_v = CORES[dados["cor"]][0]
    d.arc([cx - r, cy - r, cx + r, cy + r], 180, 180 + dados["pct"] * 1.8, fill=cor_v, width=32)
    f = F("bold", 72)
    t = f'{dados["pct"]}%'
    d.text((cx - d.textlength(t, font=f) / 2, cy - 92), t, font=f, fill=INK)
    sw = d.textlength(dados["nivel"], font=F("bold", 24)) + 32
    _selo(d, cx - sw / 2, cy + 18, dados["nivel"], dados["cor"], F, 24, cheio=True)
    # frase e pendências à direita
    rx = x + 420
    fg, bg = CORES[dados["cor"]]
    fy = y + 100
    fr = F("med", 23)
    linhas, atual = [], ""
    for p in dados["frase"].split():
        teste = (atual + " " + p).strip()
        if d.textlength(teste, font=fr) <= x1 - rx - 40:
            atual = teste
        else:
            linhas.append(atual); atual = p
    linhas.append(atual)
    linhas = linhas[:3]
    d.rounded_rectangle([rx, fy, x1, fy + 28 + 32 * len(linhas)], radius=16, fill=bg)
    for k, ln in enumerate(linhas):
        d.text((rx + 20, fy + 14 + k * 32), ln, font=fr, fill=fg)
    py = fy + 28 + 32 * len(linhas) + 26
    for p in dados["pendencias"]:
        d.ellipse([rx + 2, py + 10, rx + 16, py + 24], fill=fg)
        d.text((rx + 30, py), p, font=F("med", 24), fill=INK)
        py += 42
    # botão
    by = max(cy + 90, py + 10)
    bx = rx
    d.rounded_rectangle([bx, by, bx + 230, by + 58], radius=29, fill=GREEN)
    d.text((bx + 34, by + 12), "Baixar PDF", font=F("bold", 26), fill=WHITE)


def licencas(im, area, dados, F):
    """Licenças: três contadores + lista de vencimentos. dados: {contadores:[{rotulo, valor, cor, pct}], lista:[{doc, cliente, prazo, cor}]}"""
    x, y, x1, y1 = area
    d = ImageDraw.Draw(im)
    gap = 20
    cs = dados["contadores"]
    w = (x1 - x - gap * (len(cs) - 1)) / len(cs)
    for i, c in enumerate(cs):
        cx = x + i * (w + gap)
        fg, bg = CORES[c["cor"]]
        d.rounded_rectangle([cx, y, cx + w, y + 170], radius=20, fill=WHITE, outline=LINE, width=2)
        d.text((cx + 26, y + 20), c["rotulo"], font=F("med", 24), fill=SUB)
        d.text((cx + 26, y + 54), str(c["valor"]), font=F("bold", 58), fill=fg)
        d.rounded_rectangle([cx + 26, y + 140, cx + w - 26, y + 150], radius=5, fill=bg)
        d.rounded_rectangle([cx + 26, y + 140, cx + 26 + (w - 52) * c["pct"] / 100, y + 150], radius=5, fill=fg)
    ly = y + 200
    rh = 92
    for it in dados["lista"]:
        fg, bg = CORES[it["cor"]]
        d.rounded_rectangle([x, ly, x1, ly + rh - 14], radius=16, fill=WHITE, outline=LINE, width=2)
        d.text((x + 24, ly + 10), it["doc"], font=F("bold", 26), fill=INK)
        d.text((x + 24, ly + 44), it["cliente"], font=F("reg", 22), fill=SUB)
        f = F("bold", 22)
        tw = d.textlength(it["prazo"], font=f) + 32
        _selo(d, x1 - 24 - tw, ly + 20, it["prazo"], it["cor"], F, 22)
        ly += rh


def alertas(im, area, dados, F):
    """Mapa com alerta MapBiomas. dados: {propriedade, alerta, area_ha, data, camada}"""
    x, y, x1, y1 = area
    d = ImageDraw.Draw(im, "RGBA")
    mh = y1 - y - 150
    # fundo tipo satélite
    mapa = Image.new("RGBA", (int(x1 - x), int(mh)), (75, 122, 52, 255))
    md = ImageDraw.Draw(mapa)
    W_, H_ = mapa.size
    md.polygon([(0, 0), (W_ * .48, 0), (W_ * .42, H_ * .4), (0, H_ * .46)], fill=(92, 140, 60))
    md.polygon([(W_ * .48, 0), (W_, 0), (W_, H_ * .38), (W_ * .53, H_ * .44)], fill=(110, 154, 65))
    md.polygon([(0, H_ * .46), (W_ * .42, H_ * .4), (W_ * .38, H_), (0, H_)], fill=(85, 127, 53))
    md.polygon([(W_ * .53, H_ * .44), (W_, H_ * .38), (W_, H_), (W_ * .58, H_)], fill=(127, 162, 74))
    md.line([(0, H_ * .72), (W_, H_ * .6)], fill=(201, 178, 138), width=10)
    md.line([(-20, H_ * .25), (W_ * .3, H_ * .35), (W_ * .55, H_ * .2), (W_ + 20, H_ * .42)], fill=(47, 111, 181), width=12, joint="curve")
    # perímetro da propriedade
    per = [(W_ * .12, H_ * .12), (W_ * .86, H_ * .08), (W_ * .92, H_ * .82), (W_ * .2, H_ * .9)]
    md.line(per + [per[0]], fill=(235, 203, 94), width=6)
    # área do alerta
    al = [(W_ * .6, H_ * .52), (W_ * .74, H_ * .48), (W_ * .78, H_ * .66), (W_ * .63, H_ * .7)]
    md.polygon(al, fill=(220, 38, 38, 150), outline=(254, 226, 226))
    md.line(al + [al[0]], fill=(255, 255, 255), width=4)
    msk = Image.new("L", mapa.size, 0)
    ImageDraw.Draw(msk).rounded_rectangle([0, 0, W_, H_], radius=20, fill=255)
    im.paste(mapa, (int(x), int(y)), msk)
    d = ImageDraw.Draw(im, "RGBA")
    # etiqueta do alerta
    lx, ly = x + W_ * .38, y + H_ * .74
    _selo(d, x + 20, y + 20, dados["camada"], "verde", F, 22, cheio=True)
    # cartão do alerta
    cy = y1 - 128
    d.rounded_rectangle([x, cy, x1, y1], radius=18, fill=WHITE, outline=RED_S, width=3)
    d.rounded_rectangle([x, cy, x + 12, y1], radius=6, fill=RED)
    d.text((x + 34, cy + 18), dados["alerta"], font=F("bold", 30), fill=INK)
    d.text((x + 34, cy + 66), f'{dados["propriedade"]}  ·  {dados["area_ha"]}  ·  {dados["data"]}', font=F("reg", 24), fill=SUB)


def _botao(d, x, y, txt, F, cor=GREEN, tam=22, contorno=False):
    f = F("bold", tam)
    w = d.textlength(txt, font=f) + 44
    h = tam + 26
    if contorno:
        d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=WHITE, outline=LINE, width=2)
        d.text((x + 22, y + 11), txt, font=f, fill=INK)
    else:
        d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=cor)
        d.text((x + 22, y + 11), txt, font=f, fill=WHITE)
    return x + w


def _cartao_processo(d, x, y, x1, it, F, novo=False):
    """Cartão de processo: selos e botões no topo, auto, matéria, local/data. Devolve y final."""
    h = 196
    d.rounded_rectangle([x, y, x1, y + h], radius=20, fill=WHITE, outline=AMBER if novo else LINE, width=3 if novo else 2)
    if novo:
        d.rounded_rectangle([x, y, x + 12, y + h], radius=6, fill=AMBER)
    sx = x + 32
    for s in it["selos"]:
        sx = _selo(d, sx, y + 20, s["txt"], s["cor"], F, 20, cheio=s.get("cheio", False)) + 12
    fb = F("bold", 20)
    we = d.textlength("Editar", font=fb) + 44
    wh = d.textlength("Histórico", font=fb) + 44
    _botao(d, x1 - 26 - we - 12 - wh, y + 18, "Histórico", F, tam=20, contorno=True)
    _botao(d, x1 - 26 - we, y + 18, "Editar", F, tam=20, contorno=True)
    d.text((x + 32, y + 72), it["titulo"], font=F("bold", 30), fill=INK)
    d.text((x + 32, y + 116), it["materia"], font=F("med", 24), fill=INK)
    d.text((x + 32, y + 152), it["info"], font=F("reg", 22), fill=SUB)
    return y + h


def doe(im, area, dados, F):
    """Monitoramento do Diário Oficial na tela de Processos.
    dados: {orgao, ultima, achados, processo:{selos, titulo, materia, info}}"""
    x, y, x1, y1 = area
    d = ImageDraw.Draw(im, "RGBA")
    # faixa de monitoramento
    fh = 196
    d.rounded_rectangle([x, y, x1, y + fh], radius=20, fill=GREEN_S)
    d.ellipse([x + 26, y + 28, x + 82, y + 84], fill=GREEN)
    # ícone de lupa
    d.ellipse([x + 39, y + 40, x + 63, y + 64], outline=WHITE, width=4)
    d.line([(x + 60, y + 61), (x + 70, y + 71)], fill=WHITE, width=5)
    d.text((x + 102, y + 26), f'Monitoramento {dados["orgao"]}', font=F("bold", 28), fill=(6, 78, 59))
    d.text((x + 102, y + 66), "Verificação automática diária de", font=F("reg", 23), fill=(6, 95, 70))
    d.text((x + 102, y + 96), "novos processos administrativos", font=F("reg", 23), fill=(6, 95, 70))
    _botao(d, x + 102, y + 138, "Verificar Agora", F, tam=21)
    d.text((x1 - 26 - d.textlength(dados["ultima"], font=F("med", 21)), y + 148), dados["ultima"], font=F("med", 21), fill=(6, 95, 70))
    # resultado
    ry = y + fh + 30
    d.text((x, ry), dados["achados"], font=F("bold", 26), fill=AMBER)
    _cartao_processo(d, x, ry + 50, x1, dados["processo"], F, novo=True)


def processos(im, area, dados, F):
    """Processos da propriedade em abas. dados: {abas:[{txt, n}], ativa, itens:[{selos, titulo, materia, info}]}"""
    x, y, x1, y1 = area
    d = ImageDraw.Draw(im, "RGBA")
    ax = x
    for i, a in enumerate(dados["abas"]):
        t = f'{a["txt"]} ({a["n"]})'
        f = F("bold" if i == dados.get("ativa", 0) else "med", 24)
        w = d.textlength(t, font=f)
        d.text((ax, y), t, font=f, fill=INK if i == dados.get("ativa", 0) else SUB)
        if i == dados.get("ativa", 0):
            d.rounded_rectangle([ax, y + 42, ax + w, y + 48], radius=3, fill=GREEN)
        ax += w + 40
    d.line([(x, y + 50), (x1, y + 50)], fill=LINE, width=2)
    cy = y + 74
    for it in dados["itens"]:
        cy = _cartao_processo(d, x, cy, x1, it, F, novo=it.get("novo", False)) + 18


def mapa(im, area, dados, F):
    """Mapa Interativo com camadas (perímetro, APP, Reserva Legal) e área medida.
    dados: {camadas:[{txt, cor}], titulo, info}"""
    x, y, x1, y1 = area
    mh = y1 - y - 150 - 62
    mapa_ = Image.new("RGBA", (int(x1 - x), int(mh)), (88, 132, 58, 255))
    md = ImageDraw.Draw(mapa_, "RGBA")
    W_, H_ = mapa_.size
    # talhões e lavouras (fundo tipo satélite)
    md.polygon([(0, 0), (W_ * .45, 0), (W_ * .40, H_ * .42), (0, H_ * .48)], fill=(120, 150, 70))
    md.polygon([(W_ * .45, 0), (W_, 0), (W_, H_ * .36), (W_ * .52, H_ * .45)], fill=(150, 160, 88))
    md.polygon([(0, H_ * .48), (W_ * .40, H_ * .42), (W_ * .36, H_), (0, H_)], fill=(104, 140, 62))
    md.polygon([(W_ * .52, H_ * .45), (W_, H_ * .36), (W_, H_), (W_ * .56, H_)], fill=(138, 156, 80))
    for k in range(9):  # linhas de plantio
        yy = H_ * .52 + k * 18
        md.line([(W_ * .58, yy), (W_ * .96, yy - 30)], fill=(160, 172, 96), width=3)
    md.line([(0, H_ * .88), (W_, H_ * .74)], fill=(201, 178, 138), width=10)  # estrada
    rio = [(-20, H_ * .30), (W_ * .22, H_ * .38), (W_ * .42, H_ * .26), (W_ * .66, H_ * .34), (W_ + 20, H_ * .22)]
    # APP ao longo do rio (faixa)
    md.line(rio, fill=(56, 189, 248, 90), width=70, joint="curve")
    md.line(rio, fill=(47, 111, 181), width=12, joint="curve")
    # Reserva Legal
    rl = [(W_ * .14, H_ * .46), (W_ * .44, H_ * .44), (W_ * .46, H_ * .80), (W_ * .18, H_ * .84)]
    md.polygon(rl, fill=(20, 83, 45, 170))
    hach = Image.new("RGBA", mapa_.size, (0, 0, 0, 0))
    hd = ImageDraw.Draw(hach)
    for k in range(-12, 30):  # hachura só dentro da Reserva Legal
        x0 = W_ * .10 + k * 22
        hd.line([(x0, H_ * .86), (x0 + 120, H_ * .42)], fill=(74, 222, 128, 110), width=3)
    msk_rl = Image.new("L", mapa_.size, 0)
    ImageDraw.Draw(msk_rl).polygon(rl, fill=255)
    hach.putalpha(Image.composite(hach.split()[3], Image.new("L", mapa_.size, 0), msk_rl))
    mapa_.alpha_composite(hach)
    base = mapa_.copy()
    md2 = ImageDraw.Draw(base, "RGBA")
    # perímetro georreferenciado com vértices
    per = [(W_ * .08, H_ * .10), (W_ * .58, H_ * .06), (W_ * .90, H_ * .16), (W_ * .94, H_ * .70),
           (W_ * .62, H_ * .92), (W_ * .12, H_ * .90)]
    md2.line(per + [per[0]], fill=(235, 203, 94), width=6)
    for px, py in per:
        md2.ellipse([px - 9, py - 9, px + 9, py + 9], fill=WHITE, outline=(235, 203, 94), width=4)
    md2.line(rl + [rl[0]], fill=(134, 239, 172), width=4)
    msk = Image.new("L", base.size, 0)
    ImageDraw.Draw(msk).rounded_rectangle([0, 0, W_, H_], radius=20, fill=255)
    im.paste(base, (int(x), int(y)), msk)
    d = ImageDraw.Draw(im, "RGBA")
    # camadas ligadas (faixa abaixo do mapa)
    ly = y + mh + 14
    d.text((x, ly + 2), "Camadas:", font=F("bold", 23), fill=INK)
    cx = x + d.textlength("Camadas:", font=F("bold", 23)) + 24
    for c in dados["camadas"]:
        d.rounded_rectangle([cx, ly + 2, cx + 28, ly + 30], radius=6, fill=GREEN)
        d.line([(cx + 6, ly + 16), (cx + 12, ly + 23), (cx + 23, ly + 9)], fill=WHITE, width=4)
        d.rounded_rectangle([cx + 40, ly + 8, cx + 62, ly + 24], radius=4, fill=tuple(c["cor"]))
        d.text((cx + 72, ly + 1), c["txt"], font=F("med", 23), fill=INK)
        cx += 72 + d.textlength(c["txt"], font=F("med", 23)) + 34
    # cartão da área medida
    cy = y1 - 128
    d.rounded_rectangle([x, cy, x1, y1], radius=18, fill=WHITE, outline=LINE, width=2)
    d.rounded_rectangle([x, cy, x + 12, y1], radius=6, fill=(235, 203, 94))
    d.text((x + 34, cy + 18), dados["titulo"], font=F("bold", 30), fill=INK)
    d.text((x + 34, cy + 66), dados["info"], font=F("reg", 24), fill=SUB)
