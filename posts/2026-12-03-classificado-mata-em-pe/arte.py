"""Arte do post 2026-12-03 (classificado de jornal). Uso: python3 arte.py"""
import os, sys, math, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "sistema"))
from render import fundo, por_logo, selo, bloco, font, BOLD, MED, GOLD, TERRA, WHITE, SOFT, W, H
from PIL import Image, ImageDraw, ImageFilter

G = "/usr/share/fonts/truetype/google-fonts/ofl/"
ANTON = G + "anton/Anton-Regular.ttf"
CR, CRB, CRS, CRI = (G + "crimsontext/CrimsonText-" + n + ".ttf" for n in ("Regular", "Bold", "SemiBold", "Italic"))
PAPEL, TINTA = (243, 236, 216), (34, 32, 28)

im = fundo(); por_logo(im); d = ImageDraw.Draw(im)
selo(d, 70, 110, "ATIVOS AMBIENTAIS")

# recorte de jornal: dois anúncios
cw, ch = 880, 815
card = Image.new("RGBA", (cw, ch), PAPEL + (255,))
c = ImageDraw.Draw(card)
random.seed(7)
for _ in range(2800):  # textura de papel
    x, y = random.randrange(cw), random.randrange(ch)
    t = random.randint(-14, 6)
    c.point((x, y), fill=tuple(max(0, min(255, v + t)) for v in PAPEL))
f = font(CRS, 30)
cab = "CLASSIFICADOS  ·  IMÓVEIS RURAIS"
c.line([(50, 48), (cw - 50, 48)], fill=TINTA, width=2)
c.text(((cw - c.textlength(cab, font=f)) / 2, 56), cab, font=f, fill=TINTA)
c.line([(50, 102), (cw - 50, 102)], fill=TINTA, width=2)

def anuncio(y, titulo, linhas):
    c.text((60, y), titulo, font=font(ANTON, 118), fill=TINTA)
    y += 172
    for ln in linhas:
        c.text((62, y), ln, font=font(CR, 40), fill=TINTA); y += 50
    return y

y = anuncio(112, "ARRENDA-SE", ["Mata nativa além da Reserva Legal e da APP.",
                                "Servidão ambiental, 15 anos ou mais.",
                                "Ideal para compensar Reserva Legal."])
c.line([(62, y + 14), (cw - 62, y + 14)], fill=(120, 112, 95), width=1)
y = anuncio(y + 24, "VENDE-SE", ["Cotas de Reserva Ambiental.",
                                 "Cada cota, 1 hectare de mata em pé."])
c.line([(62, y + 14), (cw - 62, y + 14)], fill=TINTA, width=2)
c.text((62, y + 24), "Tratar com o consultor ambiental.", font=font(CRI, 42), fill=TINTA)
# círculo de caneta em volta do ARRENDA-SE
pts = []
cx, cy, rx, ry = 330, 186, 318, 84
for i in range(0, 400):
    a = i / 360 * 2 * math.pi - 0.5
    k = 1 + 0.03 * math.sin(i / 23)
    pts.append((cx + rx * k * math.cos(a), cy + ry * k * math.sin(a) + i * 0.04))
c.line(pts, fill=TERRA + (255,), width=7, joint="curve")

card = card.rotate(-2.2, resample=Image.BICUBIC, expand=True)
sombra = Image.new("RGBA", im.size, (0, 0, 0, 0))
px, py = (W - card.width) // 2, 200
sombra.paste((0, 0, 0, 150), (px + 14, py + 22), card.split()[3])
im.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(18)))
im.alpha_composite(card, (px, py))

d = ImageDraw.Draw(im)
y = bloco(d, 70, 1078, "Não é piada. É compensação\nde Reserva Legal.", font(BOLD, 50), WHITE, 950, 1.18,
          ["compensação", "de", "reserva", "legal"])
fr = font(MED, 30)
d.text((70, H - 100), "PRUMO Hub", font=fr, fill=SOFT)
t = "hub.prumo.site"
d.text((W - 70 - d.textlength(t, font=fr), H - 100), t, font=fr, fill=GOLD)
im.convert("RGB").save(os.path.join(AQUI, "slide_01.jpg"), "JPEG", quality=92, optimize=True)
print("ok")
