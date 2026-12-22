"""Monta os 7 vídeos novos (n01, n03, n05, n07, n09, n11, n13) a partir do gameplay
gravado por capture_social.gd (render_all.sh). Uso: python3 build_videos2.py [n01 n03 ...]"""
import sys
from v2_lib import *

Y_TOP = 330      # faixa de título (abaixo da barra superior do app)
RED, YEL, CYA, PNK, GRN = '#FF3B4E', '#FFD84A', '#5FE0FF', '#FF5FB0', '#7CFF8A'


def T(name, *items):
    return overlay_png(name, list(items))


def n01():
    a = T('n01_a', dict(text='SÓ 1% PASSA\nDESSA FASE', cy=Y_TOP + 60, size=132, color='#FFFFFF', box=RED, rot=2))
    b = T('n01_b', dict(text='Mundo 7: Forja', cy=Y_TOP + 270, size=80, color=YEL))
    c = T('n01_c', dict(text='QUASE...', cy=Y_TOP + 60, size=140, color=YEL))
    d = T('n01_d', dict(text='CAIU NA LAVA!', cy=Y_TOP + 60, size=140, color='#FFFFFF', box=RED, rot=-2))
    e = T('n01_e', dict(text='VOCÊ\nCONSEGUIRIA?', cy=Y_TOP + 110, size=140, color=YEL))
    s = [seg('n01_s1', 'f1', 0.0, 3.0, [(a, 0, 3.0), (b, 0.9, 3.0)], zoom=1.0, zoom_to=1.08),
         seg('n01_s2', 'f2', 0.6, 3.0, [(c, 0.0, 1.5), (d, 1.5, 3.0)], flash=True),
         seg('n01_s3', 'f1', 1.6, 1.8, [(e, 0.0, 1.8)], speed=0.5, eq='saturation=1.15'),
         end_card('n01_end', 'f1', 2.0)]
    return concat('n01', s, music_start=4.8)


def n03():
    a = T('n03_a', dict(text='POV:', cy=Y_TOP, size=120, color=YEL),
          dict(text='seu primeiro pulo\nno Mundo Cyber', cy=Y_TOP + 190, size=100, color='#FFFFFF'))
    b = T('n03_b', dict(text='e você percebe que\na torre não acaba', cy=Y_TOP + 80, size=96, color='#FFFFFF'))
    c = T('n03_c', dict(text='NUNCA', cy=Y_TOP + 340, size=170, color='#FFFFFF', box=PNK, rot=-3))
    s = [seg('n03_s1', 'p1', 0.0, 3.4, [(a, 0, 3.4)]),
         seg('n03_s2', 't3', 0.0, 3.0, [(b, 0.0, 3.0), (c, 1.3, 3.0)], flash=True),
         end_card('n03_end', 'p1', 2.5)]
    return concat('n03', s, music_start=9.75)


def n05():
    names = {7: ('PASTEL', 'r1', '#FF8BC2'), 6: ('CRISTAL', 'r2', CYA), 5: ('SELVA', 'r3', GRN),
             4: ('DOURADA', 'r4', YEL), 3: ('ORBITAL', 'r5', '#6FB6FF'), 2: ('CYBER', 'r6', PNK),
             1: ('FORJA', 'r7', '#FF7A1A')}
    hook = T('n05_h', dict(text='RANKING', cy=Y_TOP, size=110, color=YEL),
             dict(text='MUNDOS MAIS\nDIFÍCEIS', cy=Y_TOP + 200, size=130, color='#FFFFFF'))
    s = [seg('n05_s0', 'r7', 0.0, 1.2, [(hook, 0, 1.2)], eq='brightness=-0.08')]
    for rank in range(7, 0, -1):
        nm, clip, col = names[rank]
        o = T('n05_%d' % rank, dict(text='#%d' % rank, cy=Y_TOP + 10, size=200, color=col),
              dict(text=nm, cy=Y_TOP + 190, size=110, color='#FFFFFF'))
        extra = []
        if rank == 1:
            extra = [(T('n05_1b', dict(text='boa sorte', cy=1180, size=80, color=YEL, rot=-3)), 0.5, 1.6)]
        s.append(seg('n05_r%d' % rank, clip, 0.3, 1.6 if rank == 1 else 1.25, [(o, 0, 2)] + extra, flash=True))
    s.append(end_card('n05_end', 'r4', 1.5))
    return concat('n05', s, music_start=2.45)


def n07():
    a = T('n07_a', dict(text='ESPERA ELE\nERRAR O PULO...', cy=1170, size=116, color='#FFFFFF'))
    cta = T('n07_c', dict(text='Blockscend · grátis na Play Store', cy=1385, size=56, color=INK,
                          box=YEL, shadow=False, maxw=860))
    loop = seg('n07_loop', 'l1', 0.0, 4.0, [(a, 0, 4.0), (cta, 0, 4.0)], zoom=1.2)
    return concat('n07', [loop, loop, loop], music_start=0.0, music_vol=0.5)


def n09():
    hook = T('n09_h', dict(text='DESAFIO', cy=Y_TOP, size=110, color='#FFFFFF', box=RED),
             dict(text='CONTE OS PULOS\nEM 5 SEGUNDOS', cy=Y_TOP + 220, size=116, color=YEL))
    s = [seg('n09_s0', 'c1', 0.2, 1.3, [(hook, 0, 1.3)], eq='brightness=-0.05')]
    nums = []
    for i in range(5):
        nums.append((T('n09_n%d' % i, dict(text=str(5 - i), cy=Y_TOP + 60, size=230, color=YEL)), i * 1.0, i * 1.0 + 1.0))
    s.append(seg('n09_s1', 'c1', 2.25, 5.0, nums, flash=True))
    q = T('n09_q', dict(text='QUANTOS\nVOCÊ CONTOU?', cy=Y_TOP + 110, size=130, color='#FFFFFF'))
    r = T('n09_r', dict(text='RESPOSTA:\n6 PULOS', cy=Y_TOP + 110, size=140, color=INK, box=YEL))
    s.append(seg('n09_s2', 'c1', 7.25, 1.4, [(q, 0, 1.4)], speed=0.5))
    s.append(seg('n09_s3', 'c1', 7.95, 1.5, [(r, 0, 1.5)], speed=0.5, flash=True))
    s.append(end_card('n09_end', 'c1', 3.0))
    return concat('n09', s, music_start=7.3)


def n11():
    a = T('n11_a', dict(text='ANTES\nDE ZERAR', cy=Y_TOP + 80, size=130, color='#FFFFFF', box='#3A4A6B'),
          dict(text='dia 1, Mundo Pastel', cy=Y_TOP + 330, size=74, color='#FFFFFF'))
    b = T('n11_b', dict(text='DEPOIS\nDE ZERAR', cy=Y_TOP + 80, size=130, color=INK, box=YEL),
          dict(text='coroa de Lenda + capa dourada', cy=Y_TOP + 330, size=72, color=YEL))
    s = [seg('n11_s1', 'b1', 0.0, 2.0, [(a, 0, 2.0)], speed=0.75, eq='saturation=0.75'),
         seg('n11_s2', 'b2', 0.0, 3.0, [(b, 0, 3.0)], zoom=1.0, zoom_to=1.1, flash=True),
         end_card('n11_end', 'b2', 1.5)]
    return concat('n11', s, music_start=12.2)


def n13():
    tour = [(1, 'PASTEL', 't1', 0.2, GRN), (2, 'CRISTAL', 'r2', 0.5, CYA), (3, 'SELVA', 'r3', 0.6, GRN),
            (4, 'DOURADA', 'r4', 0.6, YEL), (5, 'ORBITAL', 't2', 0.4, '#6FB6FF'), (6, 'CYBER', 'r6', 0.6, PNK),
            (7, 'FORJA', 't4', 0.6, '#FF7A1A')]
    hook = T('n13_h', dict(text='TOUR PELA TORRE\nEM 10 SEGUNDOS', cy=Y_TOP + 90, size=118, color='#FFFFFF'))
    s = [seg('n13_s0', 't1', 0.0, 1.1, [(hook, 0, 1.1)])]
    for n, nm, clip, st, col in tour:
        # indicador de andar estilo elevador
        o = T('n13_%d' % n, dict(text='ANDAR %d/7' % n, cy=Y_TOP - 10, size=78, color=INK, box=col, shadow=False),
              dict(text=nm, cy=Y_TOP + 150, size=128, color='#FFFFFF'))
        s.append(seg('n13_w%d' % n, clip, st, 1.25, [(o, 0, 2)], speed=1.2 if clip.startswith('t') else 1.0))
    s.append(end_card('n13_end', 't4', 2.5))
    return concat('n13', s, music_start=0.0)


if __name__ == '__main__':
    todo = sys.argv[1:] or ['n01', 'n03', 'n05', 'n07', 'n09', 'n11', 'n13']
    for n in todo:
        out, dur, size = globals()[n]()
        print(n, '%.1fs' % dur, '%.2f MB' % (size / 1048576))
