"""Gera o voo de satélite (espaço → Rio Grande do Sul) usado na abertura do Reels "Real".

Imagem: NASA Earth Observatory, Blue Marble Next Generation (dez/2004), domínio público.
Contorno do RS: malha estadual (IBGE), arquivo GeoJSON.

Uso: python3 video/satelite/globo.py blue_marble_21600.jpg rs.geojson pasta_quadros [quadros]
Depois: ffmpeg -framerate 30 -i pasta_quadros/%04d.jpg -c:v libx264 -crf 16 -pix_fmt yuv420p video/public/satelite.mp4
"""
import json
import math
import os
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import map_coordinates

Image.MAX_IMAGE_PIXELS = None
W, H = 1080, 1920
SS = 2  # supersampling do contorno

src, geo, out = sys.argv[1], sys.argv[2], sys.argv[3]
N = int(sys.argv[4]) if len(sys.argv) > 4 else 270
os.makedirs(out, exist_ok=True)

print('carregando textura...')
base = Image.open(src).convert('RGB')
niveis = []
for largura in (21600, 10800, 5400, 2700):
    im = base if largura == base.width else base.resize((largura, largura // 2), Image.LANCZOS)
    niveis.append(np.asarray(im))
del base

feat = json.load(open(geo))['features'][0]['geometry']
anel = np.array(feat['coordinates'][0][0] if feat['type'] == 'MultiPolygon' else feat['coordinates'][0])

rng = np.random.default_rng(3)
estrelas = np.zeros((H, W, 3), np.float32)
for _ in range(900):
    x, y = rng.integers(0, W), rng.integers(0, H)
    estrelas[y, x] = rng.uniform(0.25, 1.0) * 255
estrelas = np.asarray(Image.fromarray(estrelas.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32) * 1.6


def ease(t):
    return t * t * (3 - 2 * t)


def camera(t):
    # centro: do Atlântico até o RS; raio (px na tela): de globo inteiro até o estado ocupar a tela
    a = ease(min(1, t / 0.5))
    lon = -24 + (-53.3 + 24) * a
    lat = 6 + (-30.2 - 6) * a
    lon += -0.4 * ease(max(0, (t - 0.6) / 0.4))
    lat += -0.3 * ease(max(0, (t - 0.6) / 0.4))
    r0, r1, r2 = 430, 6600, 7400
    if t < 0.78:
        r = r0 * (r1 / r0) ** ease(t / 0.78)
    else:
        r = r1 + (r2 - r1) * ease((t - 0.78) / 0.22)
    return math.radians(lon), math.radians(lat), r


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
cy = H * 0.55


def quadro(i):
    t = i / (N - 1)
    l0, p0, R = camera(t)
    x = (xx - W / 2) / R
    y = -(yy - cy) / R
    rho = np.sqrt(x * x + y * y)
    dentro = rho < 1
    rr = np.clip(rho, 1e-9, 1)
    c = np.arcsin(rr)
    sc, cc = np.sin(c), np.cos(c)
    lat = np.arcsin(np.clip(cc * math.sin(p0) + y * sc * math.cos(p0) / rr, -1, 1))
    lon = l0 + np.arctan2(x * sc, rr * cc * math.cos(p0) - y * sc * math.sin(p0))

    # nível da textura conforme o zoom
    nivel = niveis[-1]
    for nv in reversed(niveis):
        nivel = nv
        if nv.shape[1] / (2 * math.pi) >= R * 0.9:
            break
    th, tw = nivel.shape[:2]
    u = ((lon / (2 * math.pi) + 0.5) % 1.0) * tw
    v = (0.5 - lat / math.pi) * th
    img = np.zeros((H, W, 3), np.float32)
    idx = np.nonzero(dentro)
    for k in range(3):
        img[..., k][idx] = map_coordinates(nivel[..., k], [v[idx], u[idx]], order=1, mode='wrap')

    # escurecimento da borda e atmosfera (só aparecem com o globo visível)
    borda = np.clip(cc, 0, 1)
    img *= (0.55 + 0.45 * borda ** 0.5)[..., None]
    halo = np.exp(-np.clip(rho - 1, 0, None) * R / 26) * (rho >= 1)
    halo_borda = np.exp(-(1 - np.clip(rho, 0, 1)) * R / 40) * dentro
    azul = np.array([110, 170, 255], np.float32)
    img += (halo * 0.9 + halo_borda * 0.35)[..., None] * azul
    fundo = estrelas * (1 - dentro)[..., None] * max(0, 1 - (R - 430) / 2500)
    img += fundo
    img = np.clip(img, 0, 255).astype(np.uint8)
    frame = Image.fromarray(img)

    # contorno do RS (dourado), entra no fim da aproximação
    alpha = ease(min(1, max(0, (t - 0.55) / 0.2)))
    if alpha > 0:
        lam = np.radians(anel[:, 0]) - l0
        phi = np.radians(anel[:, 1])
        px = R * np.cos(phi) * np.sin(lam)
        py = R * (math.cos(p0) * np.sin(phi) - math.sin(p0) * np.cos(phi) * np.cos(lam))
        pts = [((W / 2 + a) * SS, (cy - b) * SS) for a, b in zip(px, py)]
        ov = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.polygon(pts, fill=(235, 203, 94, int(22 * alpha)))
        d.line(pts + [pts[0]], fill=(235, 203, 94, int(255 * alpha)), width=7 * SS, joint='curve')
        ov = ov.resize((W, H), Image.LANCZOS)
        glow = ov.filter(ImageFilter.GaussianBlur(10))
        frame = frame.convert('RGBA')
        frame.alpha_composite(glow)
        frame.alpha_composite(ov)
        frame = frame.convert('RGB')
    frame.save(os.path.join(out, f'{i:04d}.jpg'), quality=93)


lista = [int(v) for v in os.environ['SOMENTE'].split(',')] if os.environ.get('SOMENTE') else range(N)
for i in lista:
    quadro(i)
    if i % 30 == 0:
        print('quadro', i, flush=True)
print('ok')
