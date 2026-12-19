import sys, os
sys.path.insert(0, '/tmp/bsw')
from lib import IMG, OUT, WFILE, WORLD, run, drawtexts

IW, IH = 1080, 1350


def jpg(name, inputs, fc, q=3):
    out = OUT + name + '.jpg'
    run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', fc, '-map', '[v]', '-frames:v', '1',
                                                   '-q:v', str(q), out])
    sz = os.path.getsize(out)
    if sz > 1.4 * 1048576:
        run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', fc, '-map', '[v]', '-frames:v', '1', '-q:v', '6', out])
    print(out, os.path.getsize(out) // 1024, 'KB')


def T(t, y, s=90, c='w', box=False):
    return {'t': t, 'y': y, 's': s, 'c': c, 'a': -1, 'b': 999, 'box': box}


def txt(texts):
    return ','.join(drawtexts(texts, 1))


def world_slide(name, w, texts, layout='bleed'):
    src = IMG + 'mundos/%s.webp' % WFILE[w]
    if layout == 'bleed':
        fc = "[0:v]scale=-2:1350:flags=lanczos,crop=1080:1350,eq=saturation=1.1," + txt(texts) + ",format=yuvj420p[v]"
    else:
        fc = ("[0:v]split[a][b];[a]scale=-2:1350,crop=1080:1350,boxblur=30:3,eq=brightness=-0.18[bg];"
              "[b]scale=1000:-2:flags=lanczos[fg];[bg][fg]overlay=40:(H-h)/2+60," + txt(texts) + ",format=yuvj420p[v]")
    jpg(name, ['-i', src], fc)


def portrait_slide(name, img, texts, ypos='center'):
    src = IMG + img
    fc = "[0:v]scale=1080:-2:flags=lanczos,crop=1080:1350:0:%s," % ('(ih-1350)/2' if ypos == 'center' else ypos)
    fc += txt(texts) + ",format=yuvj420p[v]"
    jpg(name, ['-i', src], fc)


def card_slide(name, texts, logo=True, c0='#13246B', c1='#2B8BE6', logo_y=330, logo_w=640):
    fc = "gradients=s=1080x1350:c0=%s:c1=%s:x0=0:y0=0:x1=1080:y1=1350:d=1[g];" % (c0, c1)
    if logo:
        fc += "[0:v]scale=%d:-1[lg];[g][lg]overlay=(W-w)/2:%d-h/2," % (logo_w, logo_y)
    else:
        fc += "[g]null,"
    fc += txt(texts) + ",format=yuvj420p[v]"
    jpg(name, ['-i', IMG + 'logo.webp'], fc)


def mode_slide(name, img, texts):
    src = IMG + img  # 432x540 -> 1080x1350 exact 2.5x
    fc = "[0:v]crop=432:504:0:36,scale=1080:1260:flags=lanczos,pad=1080:1350:0:90:color=#13246B," + txt(texts) + ",format=yuvj420p[v]"
    jpg(name, ['-i', src], fc)


# ---- dia03: carrossel 7 mundos ----
card_slide('dia03_1', [T('7 MUNDOS', 720, 140, 'y'), T('PARA ESCALAR', 880, 100), T('arrasta pro lado', 1080, 60, 'c')])
cols = {1: 'p', 2: 'c', 3: 'g', 4: 'y', 5: 'c', 6: 'p', 7: 'o'}
desc = {1: 'onde tudo começa', 2: 'gelo e reflexo', 3: 'cipós e lagos tóxicos', 4: 'pôr do sol nas alturas',
        5: 'pulo no espaço', 6: 'neon e precisão', 7: 'o último, feito de lava'}
for w in range(1, 8):
    world_slide('dia03_%d' % (w + 1), w, [T('MUNDO %d' % w, 140, 80), T(WORLD[w].upper(), 260, 140, cols[w]),
                                          T(desc[w], 1200, 64, box=True)])

# ---- dia08: foto final especial ----
portrait_slide('dia08', 'final-coroa.webp', [T('ZERAR TEM', 130, 100, 'w'), T('RECOMPENSA', 255, 110, 'y')], ypos='ih-1350')

# ---- dia12: carrossel guia pais ----
card_slide('dia12_1', [T('GUIA RÁPIDO', 700, 110, 'y'), T('PARA PAIS', 840, 110), T('modo criança do Blockscend', 1010, 62, 'c')])
mode_slide('dia12_2', 'modo-aventura.webp', [T('1. APELIDO SORTEADO', 1180, 80, 'y', box=True),
                                              T('sem precisar criar nome', 1290, 52, box=True)])
mode_slide('dia12_3', 'modo-online.webp', [T('2. ANÚNCIOS INFANTIS', 1180, 80, 'y', box=True),
                                            T('adequados para crianças', 1290, 52, box=True)])
mode_slide('dia12_4', 'modo-acorrentado.webp', [T('3. COMPRA SÓ COM ADULTO', 1180, 74, 'y', box=True),
                                                 T('o jogo pede para chamar um adulto', 1290, 50, box=True)])
card_slide('dia12_5', [T('GRÁTIS NA', 720, 110, 'w'), T('PLAY STORE', 850, 110, 'y'), T('link na bio', 1010, 66, 'c')])

# ---- dia16: foto orbital ----
world_slide('dia16', 5, [T('MUNDO 5', 150, 80), T('ORBITAL', 280, 150, 'c'), T('aqui o chão é opcional', 1210, 66, box=True)])

# ---- dia20: carrossel final/conquistas ----
portrait_slide('dia20_1', 'final-zerou.webp', [T('O QUE ACONTECE', 1080, 90), T('QUANDO VOCÊ ZERA?', 1190, 90, 'y')], ypos='120')
portrait_slide('dia20_2', 'final-jornada.webp', [T('SUA JORNADA', 110, 96, 'y'), T('EM NÚMEROS', 220, 80)], ypos='ih-1350')
portrait_slide('dia20_3', 'final-lenda.webp', [T('VIRE LENDA', 120, 110, 'y'), T('e ganhe a coroa', 235, 70)], ypos='ih-1350')
card_slide('dia20_4', [T('50 FASES. 7 MUNDOS.', 720, 84, 'w'), T('1 FINAL ESPECIAL.', 840, 96, 'y'),
                       T('consegue chegar lá?', 1000, 64, 'c')])

# ---- dia25: foto forja ----
world_slide('dia25', 7, [T('O ÚLTIMO MUNDO', 150, 96), T('É FEITO DE LAVA', 270, 96, 'o'), T('Mundo 7: Forja', 1210, 66, box=True)])
