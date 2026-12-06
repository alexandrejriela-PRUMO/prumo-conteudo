"""Áudio do Reels "Caos" (src/Caos.tsx): efeitos sincronizados + trilha própria que para no cartão amarelo.

Uso: python3 audio/mixa_caos.py roteiro.json saida.wav
Os tempos (em quadros, 30 por segundo) espelham a constante T de src/Caos.tsx.
"""
import json
import os
import sys

import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import sintetiza as syn  # noqa: E402
from mixa_v3 import SR, db, master, meter, place  # noqa: E402

FPS = 30
T = dict(janelas=150, soco=300, volta=390, suga=404, cobre=452, prumo=470, fim=604, total=754)


def spawn_at(i, n):
    return 0 if i == 0 else round(14 + 92 * (1 - (1 - i / (n - 1)) ** 2))


def main(roteiro, saida):
    r = json.load(open(roteiro))
    n_arq = len(r['arquivos'])
    total = T['total'] / FPS
    n = int(total * SR)
    S = {
        'whoosh': syn.whoosh(), 'whoosh_s': syn.whoosh(0.35), 'pop': syn.pop(), 'pop_lo': syn.pop(560),
        'pop_hi': syn.pop(1100), 'tick': syn.tick(), 'tick_hi': syn.tick(3400), 'stamp': syn.stamp(),
        'ding': syn.ding(), 'riser': syn.riser(), 'clap': syn.clap(), 'kick': syn.kick(),
    }
    sfx = np.zeros(n)

    def ev(nome, quadro, ganho):
        place(sfx, S[nome], quadro / FPS, db(ganho))

    # clique duplo no arquivo original
    ev('tick', 10, -10)
    ev('tick', 14, -10)
    # arquivos se multiplicando (cada vez mais rápido)
    for i in range(1, n_arq):
        ev(['pop', 'pop_hi', 'pop_lo'][i % 3], spawn_at(i, n_arq), -15 - min(6, i * 0.3))
    # janelas e áreas em vermelho
    ev('whoosh', T['janelas'] - 4, -12)
    for k in range(3):
        ev('pop_lo', T['janelas'] + 12 + 24 * k, -11)
        ev('tick_hi', T['janelas'] + 92 + 12 * k, -9)
    # cartão amarelo: uma batida seca por palavra
    palavras = sum(len(l.split()) for l in r['soco'])
    ev('whoosh_s', T['soco'] - 6, -10)
    for k in range(palavras):
        ev('kick', T['soco'] + 4 + 7 * k, -6)
        ev('stamp', T['soco'] + 4 + 7 * k, -14)
    # tudo sugado para o PRUMO
    ev('whoosh', T['volta'] - 4, -12)
    ev('pop_lo', T['suga'] - 10, -9)
    for i in range(n_arq):
        if i % 2 == 0:
            ev('tick', T['suga'] + round(i * 1.9) + 12, -17)
    ev('riser', T['cobre'] - 14, -9)
    ev('ding', T['prumo'] + 2, -10)
    # cena do módulo
    for k in range(4):
        ev(['tick', 'pop', 'tick_hi', 'pop_hi'][k], T['prumo'] + 20 + 18 * k, -16)
    # cartão final
    ev('pop', T['fim'] + 2, -10)
    ev('pop_hi', T['fim'] + 22, -10)

    # trilha: entra com a bagunça, para seco no cartão amarelo, volta cheia no PRUMO
    m = syn.music(total + 0.5, groove=1, full_bar=2, arp_bar=4, crash_bar=None)[:n]
    if len(m) < n:
        m = np.pad(m, (0, n - len(m)))
    m2 = syn.music(total + 0.5, groove=0, full_bar=0, arp_bar=1, crash_bar=None)
    a, b = int(T['soco'] / FPS * SR), int(T['volta'] / FPS * SR)
    m[a:] = 0
    resto = m2[: n - b]
    m[b:b + len(resto)] = resto
    place(m, syn.crash(), T['prumo'] / FPS, 0.35)
    place(m, syn.crash(), T['fim'] / FPS, 0.25)
    fade = int(1.4 * SR)
    m[-fade:] *= np.linspace(1, 0, fade)
    fi = int(0.12 * SR)
    m[:fi] *= np.linspace(0, 1, fi)
    m = syn.norm(m, 0.9)
    m *= db(-19 - meter.integrated_loudness(m))

    mix = master(sfx + m)
    sf.write(saida, np.stack([mix, mix], 1).astype(np.float32), SR)
    print('áudio ok', round(total, 2), 's  LUFS', round(meter.integrated_loudness(mix), 1))


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
