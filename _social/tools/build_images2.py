"""Monta as 7 imagens/carrosséis novos (n02, n04, n06, n08, n10, n12, n14), 1080x1350.
Fontes: stills renderizados no Godot (capture_social.gd com override 1080x1350), quadros dos
clipes de gameplay novo e as artes dos 7 mundos do site. Uso: python3 build_images2.py [n02 ...]"""
import sys, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
from v2_lib import LILITA, NUNITO, LOGO, ICON, OUT, SITE, INK, font, fit_font

W, H = 1080, 1350
ST = '/home/claude/cap/stills/'
MUN = SITE + '/img/mundos/'
WORLDS = [('PASTEL', '1-pastel', '#FF8BC2'), ('CRISTAL', '2-cristal', '#5FE0FF'), ('SELVA', '3-selva', '#3CFFA0'),
          ('DOURADA', '4-dourada', '#FFBE50'), ('ORBITAL', '5-orbital', '#4FA8FF'), ('CYBER', '6-cyber', '#FF3CB4'),
          ('FORJA', '7-forja', '#FF7A1A')]
YEL, RED, WHITE = '#FFD84A', '#FF3B4E', '#FFFFFF'


def nun(size, weight='Black'):
    f = ImageFont.truetype(NUNITO, size)
    f.set_variation_by_name(weight)
    return f


def grad(c0, c1, size=(W, H), diag=False):
    a = Image.new('RGB', size, c0)
    b = Image.new('RGB', size, c1)
    m = Image.linear_gradient('L').resize(size)
    if diag:
        m = m.rotate(-30, expand=False, fillcolor=128).resize(size)
    return Image.composite(b, a, m).convert('RGBA')


def cover(path, size):
    im = Image.open(path).convert('RGB')
    return ImageOps.fit(im, size, Image.LANCZOS).convert('RGBA')


def rounded(im, r):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, im.size[0] - 1, im.size[1] - 1), r, fill=255)
    out = im.copy()
    out.putalpha(m)
    return out


def paste_card(base, im, xy, r=36, shadow=24, border=None, bw=6):
    """Cola imagem com cantos arredondados, sombra suave e borda opcional."""
    x, y = xy
    if shadow:
        sh = Image.new('RGBA', base.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((x + 6, y + 16, x + im.size[0] + 6, y + im.size[1] + 16), r,
                                             fill=(5, 3, 20, 150))
        base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(shadow)))
    base.alpha_composite(rounded(im, r), (x, y))
    if border:
        ImageDraw.Draw(base).rounded_rectangle((x, y, x + im.size[0] - 1, y + im.size[1] - 1), r, outline=border,
                                               width=bw)


def text(base, s, cy, size, color=WHITE, f=None, stroke=None, maxw=980, cx=None, shadow=True, anchor_left=None,
         spacing=1.05, sfill=INK):
    """Texto centralizado (ou alinhado à esquerda em anchor_left) com contorno e sombra."""
    f = f or LILITA
    ft, size = fit_font(s, size, maxw, f) if f == LILITA else (nun(size), size)
    if f != LILITA:
        while max(ft.getbbox(l)[2] for l in s.split('\n')) > maxw and size > 16:
            size -= 2
            ft = nun(size)
    cx = W // 2 if cx is None else cx
    lines = s.split('\n')
    lh = int(size * spacing)
    y0 = cy - lh * len(lines) // 2
    sw = stroke if stroke is not None else max(4, size // 9)
    layer = Image.new('RGBA', base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for i, l in enumerate(lines):
        w = ft.getbbox(l)[2]
        x = anchor_left if anchor_left is not None else cx - w // 2
        if shadow:
            d.text((x, y0 + i * lh + max(4, size // 12)), l, font=ft, fill=(5, 3, 20, 140), stroke_width=sw,
                   stroke_fill=(5, 3, 20, 140))
    if shadow:
        layer = layer.filter(ImageFilter.GaussianBlur(3))
        d = ImageDraw.Draw(layer)
    for i, l in enumerate(lines):
        w = ft.getbbox(l)[2]
        x = anchor_left if anchor_left is not None else cx - w // 2
        d.text((x, y0 + i * lh), l, font=ft, fill=color, stroke_width=sw, stroke_fill=sfill)
    base.alpha_composite(layer)


def pill(base, s, cx, cy, size, fill, color=INK, f=None, padx=34, pady=16, r=None, outline=None):
    f = f or LILITA
    ft = font(size, f) if f == LILITA else nun(size)
    w = ft.getbbox(s)[2]
    h = int(size * 1.0)
    d = ImageDraw.Draw(base)
    box = (cx - w // 2 - padx, cy - h // 2 - pady, cx + w // 2 + padx, cy + h // 2 + pady)
    d.rounded_rectangle(box, r or (h // 2 + pady), fill=fill, outline=outline, width=5 if outline else 0)
    d.text((cx - w // 2, cy - h // 2 - (size * 0.08 if f == LILITA else size * 0.18)), s, font=ft, fill=color)
    return box


def logo(base, cx, y, w):
    lg = Image.open(LOGO).convert('RGBA')
    lg = lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS)
    base.alpha_composite(lg, (cx - w // 2, y))


def footer(base, s='GRÁTIS NA PLAY STORE', dark=True):
    d = ImageDraw.Draw(base)
    d.rectangle((0, H - 96, W, H), fill=(12, 9, 36, 235) if dark else (255, 216, 74, 255))
    ic = Image.open(ICON).convert('RGBA').resize((58, 58), Image.LANCZOS)
    base.alpha_composite(rounded(ic, 14), (48, H - 77))
    d.text((120, H - 70), '@blockscend.game', font=nun(30), fill=WHITE if dark else INK)
    ft = font(32)
    w = ft.getbbox(s)[2]
    d.text((W - 44 - w, H - 66), s, font=ft, fill=YEL if dark else INK)


def vignette(base, strength=170):
    m = Image.new('L', base.size, 0)
    ImageDraw.Draw(m).ellipse((-300, -250, W + 300, H + 250), fill=255)
    m = ImageOps.invert(m.filter(ImageFilter.GaussianBlur(160)))
    m = m.point(lambda v: int(v * strength / 255))
    dark = Image.new('RGBA', base.size, (6, 4, 24, 255))
    dark.putalpha(m)
    base.alpha_composite(dark)


def save(base, name):
    p = OUT + name + '.jpg'
    q = 92
    while True:
        base.convert('RGB').save(p, quality=q, optimize=True, progressive=True)
        if os.path.getsize(p) <= 1.45 * 1048576 or q < 60:
            break
        q -= 5
    print(name, os.path.getsize(p) // 1024, 'KB')
    return p


def darken_band(base, y0, y1, top=True, a=210):
    g = Image.linear_gradient('L').resize((W, y1 - y0))
    if top:
        g = ImageOps.invert(g)
    g = g.point(lambda v: int(v * a / 255))
    dk = Image.new('RGBA', (W, y1 - y0), (8, 5, 28, 255))
    dk.putalpha(g)
    base.alpha_composite(dk, (0, y0))


# ------------------------------------------------------------------ n02 mês do aniversário
def n02():
    b = grad('#1B0F4A', '#0A1838')
    # brilho
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((140, -260, 940, 420), fill=(255, 120, 200, 90))
    b.alpha_composite(gl.filter(ImageFilter.GaussianBlur(120)))
    text(b, 'O MÊS DO SEU ANIVERSÁRIO', 92, 70, YEL)
    text(b, 'DIZ QUAL É O SEU MUNDO', 178, 84, WHITE)
    months = ['JAN', 'FEV', 'MAR', 'ABR', 'MAI', 'JUN', 'JUL', 'AGO', 'SET', 'OUT', 'NOV', 'DEZ']
    mp = [4, 0, 2, 1, 3, 5, 6, 0, 3, 5, 2, 1]
    cw, ch, gx, gy = 316, 204, 26, 18
    x0 = (W - (cw * 3 + gx * 2)) // 2
    y0 = 252
    for i, m in enumerate(months):
        r, c = divmod(i, 3)
        x, y = x0 + c * (cw + gx), y0 + r * (ch + gy)
        nm, f, col = WORLDS[mp[i]]
        im = cover(MUN + f + '.webp', (cw, ch))
        darken = Image.new('RGBA', (cw, ch), (0, 0, 0, 0))
        g = Image.linear_gradient('L').resize((cw, ch)).point(lambda v: int(v * 0.8))
        dk = Image.new('RGBA', (cw, ch), (8, 5, 28, 255))
        dk.putalpha(g)
        im.alpha_composite(dk)
        paste_card(b, im, (x, y), r=30, shadow=14, border=col, bw=5)
        pill(b, m, x + 64, y + 40, 34, col, INK, padx=18, pady=8)
        text(b, nm, y + ch - 46, 50, WHITE, cx=x + cw // 2, maxw=cw - 30)
        if mp[i] == 6:
            pill(b, 'RARO', x + cw - 62, y + 40, 28, RED, WHITE, padx=14, pady=7)
    text(b, 'Salva e manda pro amigo descobrir o dele', 1192, 42, WHITE, f=NUNITO, stroke=0)
    footer(b)
    save(b, 'n02')


# ------------------------------------------------------------------ n04 expectativa x realidade
def ev_slide(name, num, exp_img, real_img, exp_txt, real_txt, last=False):
    b = Image.new('RGBA', (W, H), (12, 9, 36, 255))
    ph = 560
    top = cover(exp_img, (W - 80, ph))
    bot = cover(real_img, (W - 80, ph))
    paste_card(b, top, (40, 92), r=34, shadow=16)
    paste_card(b, bot, (40, 92 + ph + 40), r=34, shadow=16)
    pill(b, '%d/3' % num, W // 2, 48, 34, YEL, INK, padx=20, pady=8)
    pill(b, 'EXPECTATIVA', 210, 150, 46, '#3CFFA0', INK)
    pill(b, 'REALIDADE', 190, 150 + ph + 40, 46, RED, WHITE)
    darken_band(b, 92 + ph - 220, 92 + ph, top=False, a=200)
    darken_band(b, 92 + 2 * ph + 40 - 220, 92 + 2 * ph + 40, top=False, a=200)
    text(b, exp_txt, 92 + ph - 70, 60, WHITE, maxw=920)
    text(b, real_txt, 92 + 2 * ph + 40 - 70, 60, YEL, maxw=920)
    footer(b, 'MANDA PRA QUEM É ASSIM' if not last else 'GRÁTIS NA PLAY STORE')
    return save(b, name)


def n04():
    # capa: diagonal dividida
    b = Image.new('RGBA', (W, H))
    a = cover(ST + 'exp2.jpg', (W, H))
    r = cover(ST + 'f2_2.2.jpg', (W, H))
    m = Image.new('L', (W, H), 0)
    ImageDraw.Draw(m).polygon([(0, 0), (W, 0), (W, 520), (0, 830)], fill=255)
    b = Image.composite(a, r, m)
    d = ImageDraw.Draw(b)
    d.line([(0, 830), (W, 520)], fill=YEL, width=14)
    darken_band(b, 0, 420, top=True, a=190)
    darken_band(b, 900, H, top=False, a=220)
    text(b, 'EXPECTATIVA', 150, 130, '#3CFFA0')
    text(b, 'vs', 270, 80, WHITE)
    text(b, 'REALIDADE', 1080, 140, RED, sfill=WHITE, stroke=10)
    text(b, 'jogando Blockscend', 1188, 52, WHITE, f=NUNITO, stroke=0)
    pill(b, 'ARRASTA', 900, 1262, 36, YEL, INK, padx=24, pady=10)
    save(b, 'n04_1')
    ev_slide('n04_2', 1, ST + 'exp2.jpg', ST + 'f2_2.2.jpg', 'o pulo perfeito de rei', 'o pulo direto pra lava')
    ev_slide('n04_3', 2, ST + 'f1_coins.jpg', ST + 'real2.jpg', 'pegar todas as moedas', 'a última moeda era em cima da lava')
    ev_slide('n04_4', 3, ST + 'duo3.jpg', ST + 'real.jpg', 'escolher a roupa mais estilosa', 'ninguém vê a roupa na lava',
             last=True)


# ------------------------------------------------------------------ n06 bastidores
def n06():
    b = grad('#0B1430', '#151040')
    bg = cover(ST + 'bast.jpg', (W, H)).filter(ImageFilter.GaussianBlur(14))
    bg = Image.blend(bg, Image.new('RGBA', (W, H), (10, 8, 34, 255)), 0.62)
    b.alpha_composite(bg)
    pill(b, 'BASTIDORES', W // 2, 78, 40, YEL, INK)
    text(b, 'A CÂMERA DOS NOSSOS\nVÍDEOS É FEITA EM CÓDIGO', 210, 74, WHITE)
    # janela de editor
    ex, ey, ew, eh = 60, 330, 640, 640
    win = Image.new('RGBA', (ew, eh), (22, 24, 38, 255))
    d = ImageDraw.Draw(win)
    d.rectangle((0, 0, ew, 52), fill=(34, 37, 56, 255))
    for i, c in enumerate(['#FF5F57', '#FEBC2E', '#28C840']):
        d.ellipse((22 + i * 32, 17, 40 + i * 32, 35), fill=c)
    d.text((140, 12), 'capture_social.gd', font=nun(24, 'Bold'), fill=(180, 186, 210))
    code = [('match', 'k'), ('  "crane":', 's'), ('    # a câmera sobe e abre', 'c'),
            ('    from_p = p - dir * (4 + e*16)', 'w'), ('    at = p + dir * (2 + e*6)', 'w'), ('  "orbit":', 's'),
            ('    var ang := t * 0.7', 'w'), ('    from_p = p + Vector3(', 'w'), ('      cos(ang), 0, sin(ang)) * 7', 'w'),
            ('  "pov":', 's'), ('    # primeira pessoa', 'c'), ('    from_p = p - dir * 3.0', 'w'),
            ('cam.look_at(smooth_at)', 'w')]
    cols = {'k': '#FF7AC6', 'w': '#E6E9F5', 's': '#FFD84A', 'c': '#6F7A9C'}
    mono = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf', 25) \
        if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf') else nun(25, 'Bold')
    y = 78
    x = 24
    for i, (ln, c) in enumerate(code):
        d.text((x, y), '%2d' % (i + 1), font=mono, fill=(90, 96, 124))
        if ln == 'match':
            d.text((x + 52, y), 'match', font=mono, fill=cols['k'])
            d.text((x + 52 + mono.getbbox('match')[2], y), ' cam_mode:', font=mono, fill=cols['w'])
        else:
            d.text((x + 52, y), ln, font=mono, fill=cols[c])
        y += 38 if ln != 'match' else 38
    code_win = win
    paste_card(b, code_win, (ex, ey), r=26, shadow=22)
    # frame de gameplay sobreposto
    shot = cover(ST + 'bast.jpg', (380, 560))
    paste_card(b, shot, (W - 380 - 50, 470), r=30, shadow=24, border=YEL, bw=6)
    pill(b, 'RESULTADO', W - 240, 470, 34, YEL, INK, padx=20, pady=8)
    # chips
    chips = [('GODOT', '#478CBF'), ('50 FASES', '#3CFFA0'), ('7 MUNDOS', '#FF8BC2'), ('FEITO NO BRASIL', YEL)]
    xs = [150, 360, 580, 860]
    for (s, c), x in zip(chips, xs):
        pill(b, s, x, 1060, 32, c, INK, padx=20, pady=10)
    text(b, 'Um estúdio indie brasileiro, a Naves Games,\nfazendo jogo e vídeo do zero.', 1170, 38, WHITE, f=NUNITO,
         stroke=0, spacing=1.3)
    footer(b)
    save(b, 'n06')


# ------------------------------------------------------------------ n08 pais
def n08():
    b = Image.new('RGBA', (W, H), (255, 248, 240, 255))
    hero = cover(ST + 'pais.jpg', (W, 640))
    b.alpha_composite(hero, (0, 0))
    darken_band(b, 0, 300, top=True, a=200)
    # curva branca
    m = Image.new('RGBA', (W, 200), (0, 0, 0, 0))
    ImageDraw.Draw(m).ellipse((-200, 60, W + 200, 460), fill=(255, 248, 240, 255))
    b.alpha_composite(m, (0, 520))
    pill(b, 'PARA PAIS E MÃES', W // 2, 70, 38, YEL, INK)
    text(b, 'SEU FILHO PODE JOGAR?', 170, 80, WHITE)
    text(b, 'Pode, e com tranquilidade:', 630, 46, INK, f=NUNITO, stroke=0, shadow=False)
    tiles = [('Para todas as idades', 'jogo pensado para a família toda', '#4FA8FF', 'TODAS'),
             ('Modo criança', 'apelido sorteado automaticamente', '#3CFFA0', 'KIDS'),
             ('Anúncios infantis', 'no modo criança, só anúncio adequado', '#FF8BC2', 'ADS'),
             ('Chame um adulto', 'aviso antes de qualquer compra', '#FFBE50', '$')]
    tw, th = 470, 220
    for i, (t1, t2, col, ic) in enumerate(tiles):
        r, c = divmod(i, 2)
        x, y = 50 + c * (tw + 40), 680 + r * (th + 22)
        card = Image.new('RGBA', (tw, th), (255, 255, 255, 255))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle((24, 28, 124, 128), 26, fill=col)
        ft = font(44 if len(ic) < 3 else 30)
        w = ft.getbbox(ic)[2]
        d.text((74 - w // 2, 78 - 26), ic, font=ft, fill=INK)
        d.text((24, 138), t1, font=font(44), fill=INK)
        d.text((24, 190), t2, font=nun(23, 'Bold'), fill=(80, 84, 110))
        # check
        d.ellipse((tw - 76, 28, tw - 24, 80), fill='#22C55E')
        d.line([(tw - 64, 55), (tw - 53, 67), (tw - 35, 42)], fill=WHITE, width=7)
        paste_card(b, card, (x, y), r=30, shadow=14)
    text(b, 'E no modo acorrentado vocês jogam juntos.', 1210, 36, INK, f=NUNITO, stroke=0, shadow=False)
    footer(b)
    save(b, 'n08')


# ------------------------------------------------------------------ n10 bingo
BINGO = ['Pegou a moeda\ne caiu logo\ndepois', 'Pisou em\n5 inimigos', 'Voou numa\nmola', 'Desviou do\nmartelo\npor um triz',
         'Caiu na\nlava', 'Zerou o\nMundo 1', 'Chegou ao\nMundo Cyber', 'Jogou\nacorrentado\ncom amigo',
         'Culpou\no lag', 'Comprou\numa roupa\nnova', 'Fez um\nCOMBO', 'Abriu\num baú',
         'Correu online\ncom 4', 'Fez as\nmissões\ndo dia', 'O bloco\ndesmoronou\nembaixo', 'Chegou na\nfase chefe']


def n10():
    # capa
    b = cover(ST + 'bingo.jpg', (W, H))
    darken_band(b, 0, 640, top=True, a=230)
    darken_band(b, 900, H, top=False, a=200)
    text(b, 'BINGO DO', 170, 110, WHITE)
    text(b, 'BLOCKSCEND', 300, 150, YEL)
    text(b, 'quantos você já fez?', 430, 56, WHITE, f=NUNITO, stroke=0)
    # mini cartela inclinada
    mini = Image.new('RGBA', (420, 420), (255, 255, 255, 255))
    d = ImageDraw.Draw(mini)
    for i in range(16):
        r, c = divmod(i, 4)
        col = ['#FF3CB4', '#5FE0FF', '#FFD84A', '#3CFFA0'][(r + c) % 4]
        d.rounded_rectangle((12 + c * 101, 12 + r * 101, 105 + c * 101, 105 + r * 101), 14, fill=col)
        if i in (0, 5, 10, 15):
            d.line([(30 + c * 101, 30 + r * 101), (88 + c * 101, 88 + r * 101)], fill=INK, width=10)
            d.line([(88 + c * 101, 30 + r * 101), (30 + c * 101, 88 + r * 101)], fill=INK, width=10)
    mini = rounded(mini, 30).rotate(-8, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', b.size, (0, 0, 0, 0))
    sh.alpha_composite(Image.new('RGBA', mini.size, (0, 0, 0, 160)), (W // 2 - mini.width // 2 + 10, 610))
    sh.putalpha(0)
    b.alpha_composite(mini, (W // 2 - mini.width // 2, 590))
    pill(b, 'ARRASTA', W // 2, 1150, 40, YEL, INK)
    footer(b)
    save(b, 'n10_1')
    # cartela
    b = grad('#2A0E5C', '#0B1E4A')
    text(b, 'BINGO DO BLOCKSCEND', 80, 70, YEL)
    text(b, 'marca no print o que você já fez', 150, 36, WHITE, f=NUNITO, stroke=0)
    cs, gap = 226, 12
    x0 = (W - (cs * 4 + gap * 3)) // 2
    y0 = 198
    palette = ['#FF3CB4', '#5FE0FF', '#FFD84A', '#3CFFA0', '#FF7A1A', '#9A7BFF']
    for i, s in enumerate(BINGO):
        r, c = divmod(i, 4)
        x, y = x0 + c * (cs + gap), y0 + r * (cs + gap)
        cell = Image.new('RGBA', (cs, cs), (255, 255, 255, 255))
        d = ImageDraw.Draw(cell)
        col = palette[(i * 5) % len(palette)]
        d.rectangle((0, 0, cs, 14), fill=col)
        lines = s.split('\n')
        ft = font(40)
        while max(ft.getbbox(l)[2] for l in lines) > cs - 26:
            ft = font(ft.size - 2)
        lh = int(ft.size * 1.08)
        ty = cs // 2 + 6 - lh * len(lines) // 2
        for k, l in enumerate(lines):
            w = ft.getbbox(l)[2]
            d.text((cs // 2 - w // 2, ty + k * lh), l, font=ft, fill=INK)
        paste_card(b, cell, (x, y), r=24, shadow=10)
    text(b, 'Salva, marca e manda pro amigo comparar', 1196, 40, WHITE, f=NUNITO, stroke=0)
    footer(b)
    save(b, 'n10_2')
    # regras
    b = cover(ST + 'chal.jpg', (W, H))
    b = Image.blend(b, Image.new('RGBA', (W, H), (12, 9, 36, 255)), 0.5)
    text(b, 'COMO JOGAR', 150, 110, YEL)
    steps = [('1', 'Salva este post'), ('2', 'Tira print da cartela'), ('3', 'Marca tudo que você já fez'),
             ('4', 'Manda pro amigo e compara')]
    for i, (n, s) in enumerate(steps):
        y = 330 + i * 170
        card = Image.new('RGBA', (920, 140), (255, 255, 255, 240))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle((20, 20, 120, 120), 26, fill=YEL)
        d.text((70 - font(70).getbbox(n)[2] // 2, 26), n, font=font(70), fill=INK)
        d.text((150, 40), s, font=font(54), fill=INK)
        paste_card(b, card, (80, y), r=30, shadow=14)
    text(b, 'Fez as 16? Respeito máximo.', 1050, 46, WHITE)
    pill(b, 'GRÁTIS NA PLAY STORE', W // 2, 1160, 46, YEL, INK)
    footer(b, 'LINK NA BIO')
    save(b, 'n10_3')


# ------------------------------------------------------------------ n12 batalha de roupas
DUOS = [('duo1', 'NINJA', 'ASTRONAUTA', '#FF3B4E', '#FF8A1F'), ('duo2', 'REI', 'ROBÔ', '#9A4BFF', '#39FF8A'),
        ('duo3', 'LAVA', 'GELO', '#FF7A1A', '#6FD6FF'), ('duo4', 'OURO', 'MECHA', '#FFCC33', '#FF6A2A')]


def vs_badge(b, cx, cy, r=86):
    d = ImageDraw.Draw(b)
    d.ellipse((cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8), fill=INK)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=YEL)
    ft = font(int(r * 1.05))
    w = ft.getbbox('VS')[2]
    d.text((cx - w // 2, cy - int(r * 0.62)), 'VS', font=ft, fill=INK)


def n12():
    # capa: 4 duelos em mosaico
    b = Image.new('RGBA', (W, H), (12, 9, 36, 255))
    tw, th = 520, 470
    for i, (f, a, c, ca, cc) in enumerate(DUOS):
        r, col = divmod(i, 2)
        im = Image.open(ST + f + '.jpg').convert('RGBA')
        im = ImageOps.fit(im.crop((140, 220, 940, 1100)), (tw, th), Image.LANCZOS)
        paste_card(b, im, (14 + col * (tw + 12), 290 + r * (th + 12)), r=26, shadow=10)
    text(b, 'BATALHA', 110, 130, YEL)
    text(b, 'DE ROUPAS', 225, 100, WHITE)
    vs_badge(b, W // 2, 290 + th + 6, 90)
    pill(b, 'ESCOLHE 1 DE CADA', W // 2, 1300, 40, YEL, INK)
    save(b, 'n12_1')
    for i, (f, a, c, ca, cc) in enumerate(DUOS):
        b = cover(ST + f + '.jpg', (W, H))
        # metades coloridas sutis
        ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(ov)
        d.rectangle((0, 0, W // 2, H), fill=ca + '30')
        d.rectangle((W // 2, 0, W, H), fill=cc + '30')
        b.alpha_composite(ov)
        darken_band(b, 0, 360, top=True, a=210)
        darken_band(b, 980, H, top=False, a=230)
        pill(b, 'DUELO %d/4' % (i + 1), W // 2, 70, 36, YEL, INK, padx=22, pady=10)
        text(b, a, 1060, 100, ca, cx=W // 4 - 10, maxw=380, sfill=INK)
        text(b, c, 1060, 100, cc, cx=3 * W // 4 + 10, maxw=380, sfill=INK)
        vs_badge(b, W // 2, 1060, 70)
        text(b, 'QUAL VOCÊ ESCOLHE?', 185, 80, WHITE)
        footer(b, 'SALVA SUA ESCOLHA' if i < 3 else 'GRÁTIS NA PLAY STORE')
        save(b, 'n12_%d' % (i + 2))


# ------------------------------------------------------------------ n14 mapa da torre
def n14():
    b = grad('#0A0F2E', '#24104A')
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((200, -300, 880, 300), fill=(255, 140, 60, 110))
    b.alpha_composite(gl.filter(ImageFilter.GaussianBlur(120)))
    text(b, 'ONDE VOCÊ PAROU?', 84, 92, YEL)
    text(b, 'o mapa da torre do Blockscend', 168, 40, WHITE, f=NUNITO, stroke=0)
    bh, gap = 126, 10
    ytop = 222
    cx_list = [380, 700] * 4
    pts = []
    for k in range(7):
        wi = 6 - k  # de cima (Forja) para baixo (Pastel)
        nm, f, col = WORLDS[wi]
        y = ytop + k * (bh + gap)
        wdt = 720 - k * 18
        x = (W - wdt) // 2 + (60 if k % 2 else -60)
        im = cover(MUN + f + '.webp', (wdt, bh))
        g = Image.linear_gradient('L').rotate(90, expand=True).resize((wdt, bh)).point(lambda v: int(v * 0.85))
        dk = Image.new('RGBA', (wdt, bh), (8, 5, 28, 255))
        dk.putalpha(ImageOps.invert(g).point(lambda v: int(v * 0.85)))
        im.alpha_composite(dk)
        paste_card(b, im, (x, y), r=26, shadow=12, border=col, bw=5)
        d = ImageDraw.Draw(b)
        d.ellipse((x + 22, y + bh // 2 - 38, x + 98, y + bh // 2 + 38), fill=col, outline=INK, width=5)
        n = str(wi + 1)
        d.text((x + 60 - font(56).getbbox(n)[2] // 2, y + bh // 2 - 34), n, font=font(56), fill=INK)
        text(b, nm, y + bh // 2, 64, WHITE, anchor_left=x + 124, maxw=500)
        if wi == 6:
            pill(b, 'TOPO', x + wdt - 90, y + bh // 2, 34, RED, WHITE, padx=18, pady=8)
        if wi == 0:
            pill(b, 'COMEÇO', x + wdt - 110, y + bh // 2, 30, '#3CFFA0', INK, padx=16, pady=8)
    text(b, 'Salva e volta aqui quando subir de andar', 1222, 40, WHITE, f=NUNITO, stroke=0)
    footer(b)
    save(b, 'n14')


if __name__ == '__main__':
    for n in sys.argv[1:] or ['n02', 'n04', 'n06', 'n08', 'n10', 'n12', 'n14']:
        globals()[n]()
