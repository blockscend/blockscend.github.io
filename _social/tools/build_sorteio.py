"""Arte do sorteio do Pacote Completo (s01.jpg, 1080x1350)."""
from PIL import Image, ImageDraw, ImageFilter
from build_images2 import (W, H, MUN, WORLDS, YEL, RED, WHITE, INK, grad, cover, paste_card, text, pill,
                           logo, footer, vignette, save, darken_band, NUNITO)


def s01():
    b = cover(MUN + '5-orbital.webp', (W, H))
    vignette(b, 200)
    darken_band(b, 0, 560, top=True, a=235)
    darken_band(b, 700, H, top=False, a=240)
    gl = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(gl).ellipse((190, 300, 890, 900), fill=(255, 216, 74, 110))
    b.alpha_composite(gl.filter(ImageFilter.GaussianBlur(140)))
    pill(b, 'SORTEIO', W // 2, 78, 46, RED, WHITE, padx=40, pady=14)
    text(b, 'VALENDO O', 190, 72, WHITE)
    text(b, 'PACOTE COMPLETO', 285, 104, YEL)
    text(b, 'para 3 jogadores', 370, 50, WHITE, f=NUNITO, stroke=0)
    logo(b, W // 2, 440, 560)
    steps = [('1', 'SIGA @blockscend.game'), ('2', 'CURTA ESTE POST'), ('3', 'COMPARTILHE NOS STORIES\nMARCANDO @blockscend.game')]
    y = 800
    for n, s in steps:
        pill(b, n, 120, y + 30, 54, YEL, INK, padx=26, pady=10)
        text(b, s, y + 30, 46 if '\n' not in s else 40, WHITE, anchor_left=190, maxw=830)
        y += 120 if '\n' not in s else 150
    text(b, 'Resultado em 05/01 · regras na legenda', 1205, 34, WHITE, f=NUNITO, stroke=0)
    footer(b)
    save(b, 's01')


if __name__ == '__main__':
    s01()
