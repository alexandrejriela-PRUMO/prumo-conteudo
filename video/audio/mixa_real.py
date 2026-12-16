"""Áudio do Reels "Real": trilha própria + efeitos sincronizados (+ narração, se houver).

Uso: python3 audio/mixa_real.py roteiro.json saida.wav
Se o roteiro tiver "voz": "caminho/da/gravacao.m4a" (relativo ao roteiro), a voz entra a partir de "voz_inicio" (s)
e a trilha abaixa enquanto ela fala.
"""
import json
import os
import subprocess
import sys
import tempfile

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sintetiza as syn  # noqa: E402
from mixa_v3 import SR, db, load, master, meter, place  # noqa: E402

FPS = 30
SOBREPOE = 6


def main(roteiro, saida):
    r = json.load(open(roteiro))
    ini = [0]
    t = r['sat_dur']
    for m in r['modulos']:
        ini.append(t - SOBREPOE)
        t = t - SOBREPOE + m['dur']
    ini.append(t - SOBREPOE)
    total_q = t - SOBREPOE + r['fim_dur']
    total = total_q / FPS
    n = int(total * SR)
    sfx = np.zeros(n)

    def ev(clip, quadro, ganho):
        place(sfx, clip, quadro / FPS, db(ganho))

    # gancho: um pop por palavra, carimbo no fim
    palavras = sum(len(l.split()) for l in r['gancho'])
    for k in range(palavras):
        ev([syn.pop(), syn.pop(1100), syn.pop(560)][k % 3], 6 + 5 * k, -16)
    ev(syn.stamp(), 6 + 5 * (palavras - 1) + 7, -10)
    # voo do satélite: subida longa até o RS aparecer
    ev(syn.riser(2.6), 95, -15)
    ev(syn.whoosh(0.8), 150, -13)
    ev(syn.ding(), 172, -14)  # contorno do RS
    ev(syn.pop(560), 114, -12)  # cartão do dado
    for k in range(6):
        ev(syn.tick(), 152 + 9 * k, -20)  # contador caindo
    ev(syn.stamp(), 208, -13)
    ev(syn.whoosh(0.35), 205, -16)  # varredura
    # módulos e fim
    for i, (q, m) in enumerate(zip(ini[1:-1], r['modulos'])):
        ev(syn.whoosh(), q - 7, -12)
        ev(syn.pop(560), q + 4, -15)
        for k in range(4):
            ev([syn.tick(), syn.pop(), syn.tick(3400), syn.pop(1100)][k], q + 20 + 18 * k, -17)
        ev(syn.ding(), q + m['dur'] - 40, -13)
    f = ini[-1]
    ev(syn.riser(), f - 33, -12)
    ev(syn.pop(), f + 2, -10)
    ev(syn.pop(1100), f + 22, -10)

    # trilha: começa só com pads no espaço e entra a batida quando o RS aparece
    m = syn.music(total + 0.5, groove=3, full_bar=4, arp_bar=6, crash_bar=None)[:n]
    if len(m) < n:
        m = np.pad(m, (0, n - len(m)))
    place(m, syn.crash(), f / FPS, 0.35)
    fade = int(1.4 * SR)
    m[-fade:] *= np.linspace(1, 0, fade)
    fi = int(0.4 * SR)
    m[:fi] *= np.linspace(0, 1, fi)
    m = syn.norm(m, 0.9)
    m *= db(-19 - meter.integrated_loudness(m))

    voz = np.zeros(n)
    if r.get('voz'):
        caminho = os.path.join(os.path.dirname(os.path.abspath(roteiro)), r['voz'])
        with tempfile.TemporaryDirectory() as tmp:
            wav = os.path.join(tmp, 'voz.wav')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', caminho, '-ac', '1', '-ar', str(SR), wav], check=True)
            v = load(wav)
        v *= db(-16 - meter.integrated_loudness(v))
        place(voz, v, r.get('voz_inicio', 0.0), 1.0)
        env = np.convolve(np.abs(voz), np.ones(int(0.25 * SR)) / int(0.25 * SR), mode='same')
        duck = np.where(env > 0.01, db(-9), 1.0)
        duck = np.convolve(duck, np.ones(int(0.15 * SR)) / int(0.15 * SR), mode='same')
        m *= duck
        sfx *= 0.6

    mix = master(sfx + m + voz)
    sf.write(saida, np.stack([mix, mix], 1).astype(np.float32), SR)
    print('áudio ok', round(total, 2), 's  LUFS', round(meter.integrated_loudness(mix), 1))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
