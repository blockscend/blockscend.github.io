import sys
sys.path.insert(0, '/tmp/bsw')
from lib import *


def P(t, y, s=96, c='w', a=0.0, b=None, box=False):
    d = {'t': t, 'y': y, 's': s, 'c': c, 'a': a, 'box': box}
    if b is not None:
        d['b'] = b
    return d


def KEEP(t, y, s=96, c='w', box=False):
    return P(t, y, s, c, a=-1, b=999, box=box)


def end_card(name, line1='BAIXE GRÁTIS', line2='NA PLAY STORE', line3='link na bio', dur=2.6, extra=None):
    fs = lambda t, m: min(m, int(1500 / max(1, len(t))))
    tx = [P(line1, 1000, fs(line1, 104), 'y'), P(line2, 1130, fs(line2, 104), 'w'), P(line3, 1300, min(72, int(1750 / len(line3))), 'c', a=0.3)]
    if extra:
        tx.append(P(extra, 1450, 56, 'w', a=0.5))
    return seg_card(name, tx, dur=dur)


def day01():
    s = [seg_trailer('d01a', (0.0, 15.8), [P('JOGO NOVO NA\nPLAY STORE', 1380, 70, 'w', a=0.3, b=11.8, box=True)],
                     clean=False)]
    return s


def day02():
    return [
        seg_trailer('d02a', 'topo', [P('3 COISAS QUE\nNINGUÉM TE CONTOU', 330, 100), P('sobre o Blockscend', 590, 70, 'y', a=0.3)]),
        seg_world('d02b', 7, [P('1', 300, 200, 'y'), P('50 FASES EM\n7 MUNDOS', 520, 100)], dur=3.2),
        seg_clip('d02c', 'acorrentado', [P('2', 150, 150, 'y'), P('CORRENTE COM\nFÍSICA DE VERDADE', 1420, 80, box=True)], speed=0.8, loops=2, dur=4.0),
        seg_clip('d02d', 'online', [P('3', 150, 150, 'y'), P('ONLINE COM\nATÉ 4 AMIGOS', 1420, 80, box=True)], speed=0.9, loops=2, dur=4.0),
        end_card('d02e'),
    ]


def day04():
    return [
        seg_trailer('d04a', 'lava', [P('POV:', 300, 120, 'y'), P('você disse "só\nmais uma fase"', 460, 92)], speed=0.6),
        seg_trailer('d04b', 'pule', [KEEP('POV:', 300, 120, 'y'), P('...e já são\n3 da manhã', 460, 92)]),
        seg_trailer('d04c', 'corrida', [P('e agora tem\nonline com amigos', 400, 88)]),
        end_card('d04d', 'SÓ MAIS UMA?', 'GRÁTIS NA PLAY STORE', 'link na bio'),
    ]


def day05():
    return [
        seg_clip('d05a', 'aventura', [
            P('PAIS, ESSE É\nPRA VOCÊS', 140, 88, 'y', b=3.2),
            P('o Blockscend agora tem', 140, 66, 'w', a=3.4),
            P('MODO CRIANÇA', 230, 100, 'y', a=3.4),
            P('apelido sorteado\nautomaticamente', 1400, 72, a=3.6, b=7.2, box=True),
            P('anúncios infantis', 1440, 72, a=7.4, b=10.6, box=True),
            P('pede para chamar um\nadulto antes de comprar', 1400, 72, a=10.8, box=True),
        ], speed=0.7, loops=2, dur=14.0),
        end_card('d05b', 'PARA TODAS', 'AS IDADES', 'grátis na Play Store, link na bio', dur=3.0),
    ]


def day06():
    return [
        seg_trailer('d06a', 'pule', [KEEP('DESAFIO:', 300, 120, 'y'), KEEP('passe sem cair', 440, 84),
                                     P('3', 900, 260, 'w', a=0.0, b=1.0), P('2', 900, 260, 'w', a=1.0, b=2.0),
                                     P('1', 900, 260, 'w', a=2.0, b=3.0)], speed=0.75),
        seg_trailer('d06b', 'lava', [P('VAI!', 900, 240, 'y', b=1.2), P('olha a lava', 400, 90, a=1.0)]),
        seg_world('d06c', 7, [P('e o último mundo\né TODO de lava', 420, 90, 'o')], dur=2.4),
        end_card('d06d', 'CONSEGUIU?', 'COMENTA "SUBI"', 'baixe grátis, link na bio'),
    ]


def day07():
    return [
        seg_clip('d07a', 'acorrentado', [
            KEEP('MARQUE QUEM VAI', 120, 92, 'y'), KEEP('TE PUXAR PRO ABISMO', 230, 92, 'y'),
            P('modo acorrentado:\n2 jogadores, 1 corrente', 1400, 70, a=3.0, box=True),
        ], speed=0.8, loops=3, boomerang=True, dur=11.0),
        end_card('d07b', 'CHAMA SUA DUPLA', 'GRÁTIS NA PLAY STORE', 'link na bio'),
    ]


def day09():
    segs = []
    tag = {1: 'p', 2: 'c', 3: 'g', 4: 'y', 5: 'c', 6: 'p', 7: 'o'}
    for w in range(1, 8):
        segs.append(seg_world('d09_%d' % w, w, [KEEP('QUAL MUNDO', 230, 110), KEEP('É O SEU?', 360, 110),
                                                 P('%d' % w, 900, 230, tag[w]), P(WORLD[w].upper(), 1100, 120, tag[w])],
                              dur=1.7, direction=1 if w % 2 else -1))
    segs.append(end_card('d09z', 'COMENTA O NÚMERO', 'DO SEU MUNDO', 'baixe grátis, link na bio'))
    return segs


def day10():
    return [
        seg_trailer('d10a', 'topo', [P('BASTIDORES DE UM', 330, 92), P('DEV INDIE BRASILEIRO', 450, 92, 'y')]),
        seg_world('d10b', 1, [P('cada mundo começa\ncom um bloco', 400, 84, box=True)], dur=3.0, style='card'),
        seg_world('d10c', 4, [P('depois vêm moedas,\nperigos e atalhos', 400, 84, box=True)], dur=3.0, style='card'),
        seg_clip('d10d', 'aventura', [P('e muito teste de pulo\nantes de lançar', 150, 74, box=True)], speed=1.0, loops=1, dur=3.5),
        end_card('d10e', 'FEITO NO BRASIL', 'POR NAVES GAMES', 'baixe grátis, link na bio'),
    ]


def day11():
    return [
        seg_clip('d11a', 'online', [
            KEEP('ATÉ 4 AMIGOS', 120, 100, 'y'), KEEP('NA MESMA CORRIDA', 235, 90),
            P('1. abra o modo online', 1440, 70, a=2.0, b=6.0, box=True),
            P('2. mande seu\ncódigo de amigo', 1400, 70, a=6.0, b=10.0, box=True),
            P('3. corram juntos', 1440, 70, a=10.0, box=True),
        ], speed=0.8, loops=5, dur=14.0),
        end_card('d11b', 'CHAMA A GALERA', 'GRÁTIS NA PLAY STORE', 'link na bio'),
    ]


def day13():
    title = [KEEP('BLOCKSCEND', 250, 110, 'y'), KEEP('EM 10 SEGUNDOS', 370, 84)]
    lab = lambda t: title + [P(t, 1350, 110, 'w', a=0.0)]
    return [
        seg_trailer('d13a', 'topo', lab('SUBA'), speed=1.6),
        seg_trailer('d13b', 'pule', lab('PULE'), speed=1.6),
        seg_trailer('d13c', 'lava', lab('DESVIE'), speed=1.6),
        seg_trailer('d13d', 'corrente', lab('SE ACORRENTE'), speed=1.6),
        seg_trailer('d13e', 'corrida', lab('CORRA ONLINE'), speed=1.6),
        seg_trailer('d13f', 'final', [P('GRÁTIS NA PLAY STORE', 1440, 70, 'w', a=0.3, box=True)], clean=False, speed=1.4),
    ]


def day14():
    return [
        seg_world('d14a', 4, [P('PACOTE', 330, 140, 'y'), P('COMPLETO', 480, 140, 'y'), P('vale a pena?', 650, 80)], dur=2.6),
        seg_trailer('d14b', 'pule', [P('+5.000 MOEDAS', 380, 110, 'y')], speed=0.9),
        seg_trailer('d14c', 'corrida', [P('SEM ANÚNCIOS', 380, 110)]),
        seg_trailer('d14d', 'corrente', [P('ROUPA EXCLUSIVA', 380, 104, 'c')]),
        end_card('d14e', 'É OPCIONAL:', 'O JOGO É GRÁTIS', 'link na bio', dur=3.0),
    ]


def day15():
    t = [KEEP('TENTE NÃO', 300, 120), KEEP('ASSISTIR DE NOVO', 430, 100, 'y')]
    return [
        seg_trailer('d15a', 'pule', t),
        seg_trailer('d15b', 'pule', t, reverse=True),
        seg_trailer('d15c', 'pule', t),
        seg_trailer('d15d', 'pule', t + [P('Blockscend, grátis na Play Store', 1450, 62, a=0.3, box=True)], reverse=True),
    ]


def day17():
    segs = []
    rounds = [(2, 'A) Cristal  B) Orbital', 'CRISTAL!', 'c'), (3, 'A) Cyber  B) Selva', 'SELVA!', 'g'),
              (5, 'A) Orbital  B) Forja', 'ORBITAL!', 'c')]
    for i, (w, opts, ans, col) in enumerate(rounds):
        segs.append(seg_world('d17_%dq' % i, w, [KEEP('QUIZ: QUE MUNDO É ESSE?', 260, 80, 'y'),
                                                  P('%d/3' % (i + 1), 380, 70), P(opts, 1400, 76, box=True)],
                              dur=2.6, direction=1))
        segs.append(seg_world('d17_%da' % i, w, [KEEP('QUIZ: QUE MUNDO É ESSE?', 260, 80, 'y'), P(ans, 950, 150, col)],
                              dur=1.3, style='card'))
    segs.append(end_card('d17z', 'ACERTOU OS 3?', 'COMENTA AÍ', 'baixe grátis, link na bio'))
    return segs


def day18():
    return [
        seg_clip('d18a', 'acorrentado', [
            KEEP('TIPOS DE DUPLA', 120, 100, 'y'), KEEP('NO MODO ACORRENTADO', 230, 80),
            P('1. o que corre\nna frente', 1400, 76, a=1.5, b=5.0, box=True),
            P('2. o que puxa\npro buraco', 1400, 76, a=5.0, b=8.5, box=True),
            P('3. o que diz\n"foi lag"', 1400, 76, a=8.5, b=12.0, box=True),
        ], speed=0.75, loops=2, boomerang=True, dur=12.0),
        end_card('d18b', 'QUAL É VOCÊ?', 'MARQUE SUA DUPLA', 'baixe grátis, link na bio'),
    ]


def day19():
    lv = {1: 1, 2: 3, 3: 4, 4: 6, 5: 7, 6: 9, 7: 10}
    col = {1: 'g', 2: 'g', 3: 'y', 4: 'y', 5: 'o', 6: 'o', 7: 'p'}
    segs = []
    for w in range(1, 8):
        segs.append(seg_world('d19_%d' % w, w, [KEEP('NÍVEL DE RAIVA', 230, 104, 'y'), KEEP('POR MUNDO', 345, 90),
                                                 P(WORLD[w].upper(), 950, 120), P('%d/10' % lv[w], 1110, 140, col[w])],
                              dur=1.5, direction=-1 if w % 2 else 1))
    segs.append(end_card('d19z', 'ATÉ ONDE', 'VOCÊ CHEGA?', 'baixe grátis, link na bio'))
    return segs


def day21():
    return [
        seg_card('d21a', [P('SEU FILHO PEDIU', 820, 96, 'w'), P('PRA COMPRAR', 940, 96, 'w'), P('NO JOGO?', 1060, 96, 'y')],
                 dur=2.6, logo=False),
        seg_clip('d21b', 'online', [P('no modo criança,\no Blockscend pede', 140, 74, box=True),
                                    P('para chamar um adulto\nantes de qualquer compra', 1400, 70, a=0.6, box=True)],
                 speed=0.6, loops=1, dur=4.0),
        seg_clip('d21c', 'aventura', [P('anúncios infantis\ne apelido sorteado', 1400, 72, box=True)], speed=1.0, dur=3.8),
        end_card('d21d', 'PARA TODAS', 'AS IDADES', 'grátis na Play Store, link na bio', dur=2.8),
    ]


def day22():
    return [
        seg_trailer('d22a', 'corrida', [P('POV:', 300, 120, 'y'), P('seu amigo disse que\nera bom nesse jogo', 470, 84)]),
        seg_clip('d22b', 'online', [KEEP('POV:', 150, 110, 'y'), P('ele não era', 1440, 90, 'w', a=0.4, box=True)],
                 speed=0.7, loops=2, dur=5.0),
        end_card('d22c', 'CHAMA ELE', 'PRA UMA REVANCHE', 'online até 4, link na bio'),
    ]


def day23():
    return [
        seg_world('d23a', 6, [P('ENTRANDO NO', 330, 100), P('MUNDO CYBER', 460, 120, 'p')], dur=4.0),
        seg_world('d23b', 6, [P('neon, grade e', 330, 84), P('pulo de precisão', 440, 84, 'c')], dur=3.0, style='card'),
        seg_world('d23c', 5, [P('antes dele: Orbital', 400, 84)], dur=2.0, direction=-1),
        end_card('d23d', 'MUNDO 6 DE 7', 'GRÁTIS NA PLAY STORE', 'link na bio'),
    ]


def day24():
    return [
        seg_trailer('d24a', 'topo', [P('COISAS QUE TODO', 300, 92), P('JOGADOR DE', 410, 92), P('BLOCKSCEND JÁ FEZ', 520, 92, 'y')]),
        seg_trailer('d24b', 'pule', [P('pegou a moeda e\ncaiu logo depois', 400, 86, box=True)]),
        seg_trailer('d24c', 'lava', [P('jurou que o\npulo tinha entrado', 400, 86, box=True)]),
        seg_trailer('d24d', 'corrente', [P('culpou a dupla', 420, 86, box=True)]),
        end_card('d24e', 'E VOCÊ?', 'COMENTA AÍ', 'baixe grátis, link na bio'),
    ]


def day26():
    return [
        seg_world('d26a', 1, [KEEP('DESAFIO DA SEMANA', 260, 96, 'y'), P('PASTEL', 1100, 110)], dur=1.1),
        seg_world('d26b', 2, [KEEP('DESAFIO DA SEMANA', 260, 96, 'y'), P('CRISTAL', 1100, 110, 'c')], dur=1.1, direction=-1),
        seg_world('d26c', 3, [KEEP('DESAFIO DA SEMANA', 260, 96, 'y'), P('SELVA', 1100, 110, 'g')], dur=1.1),
        seg_world('d26d', 4, [KEEP('DESAFIO DA SEMANA', 260, 96, 'y'), P('CHEGUE À', 900, 110),
                              P('DOURADA', 1040, 140, 'y')], dur=2.8, direction=-1),
        end_card('d26e', 'POSTA O PRINT', 'E MARCA A GENTE', '@blockscend.game'),
    ]


def day27():
    return [
        seg_trailer('d27a', 'lava', [KEEP('EM CÂMERA LENTA', 300, 100), KEEP('FICA AINDA MAIS BONITO', 420, 76, 'y')], speed=0.45),
        seg_trailer('d27b', 'corrente', [P('até a corrente\ntem física', 400, 84, a=0.5)], speed=0.55),
        end_card('d27c', 'BLOCKSCEND', 'GRÁTIS NA PLAY STORE', 'link na bio'),
    ]


def day28():
    return [
        seg_clip('d28a', 'acorrentado', [
            KEEP('UM JOGO PRA JOGAR', 120, 90, 'y'), KEEP('COM SEU FILHO', 230, 90, 'y'),
            P('modo acorrentado:\num depende do outro', 1400, 72, a=1.0, b=6.0, box=True),
            P('livre para\ntodas as idades', 1400, 72, a=6.0, box=True),
        ], speed=0.8, loops=2, boomerang=True, dur=10.0),
        end_card('d28b', 'JOGUEM JUNTOS', 'GRÁTIS NA PLAY STORE', 'link na bio'),
    ]


def day29():
    segs = []
    for w in range(1, 8):
        segs.append(seg_world('d29_%d' % w, w, [KEEP('50 FASES.', 300, 110), KEEP('7 MUNDOS.', 420, 110, 'c'),
                                                 KEEP('1 ESTÚDIO INDIE BR.', 540, 90, 'y')], dur=0.9, style='card'))
    segs.append(seg_card('d29z', [P('OBRIGADO', 950, 120, 'y'), P('POR JOGAR!', 1080, 110),
                                  P('manda sua sugestão\nnos comentários', 1260, 66, 'c', a=0.4)], dur=3.2))
    return segs


def day30():
    segs = [seg_trailer('d30a', 'topo', [P('30 DIAS DE', 320, 110), P('BLOCKSCEND', 445, 120, 'y')])]
    for w in range(1, 8):
        segs.append(seg_world('d30_%d' % w, w, [P(WORLD[w].upper(), 950, 120)], dur=0.7, direction=1 if w % 2 else -1))
    segs.append(seg_trailer('d30z', 'final', [P('E AÍ, JÁ CHEGOU', 1360, 80, 'w', a=0.2), P('AO TOPO?', 1470, 90, 'y', a=0.2)],
                            clean=False))
    return segs


DAYS = {1: day01, 2: day02, 4: day04, 5: day05, 6: day06, 7: day07, 9: day09, 10: day10, 11: day11, 13: day13,
        14: day14, 15: day15, 17: day17, 18: day18, 19: day19, 21: day21, 22: day22, 23: day23, 24: day24,
        26: day26, 27: day27, 28: day28, 29: day29, 30: day30}

if __name__ == '__main__':
    sel = [int(x) for x in sys.argv[1:]] or sorted(DAYS)
    for d in sel:
        assemble('dia%02d' % d, DAYS[d]())
