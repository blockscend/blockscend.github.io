"""Biblioteca de edição dos posts novos (n01..n14) do Blockscend.

Vídeos: trechos de gameplay novo gravados com o Movie Maker do Godot
(_social/tools/capture_social.gd, 720x1280 30 fps) escalados para 1080x1920,
textos em PNG (Lilita One) sobrepostos com ffmpeg, card final "Grátis na Play Store".
"""
import os, subprocess, hashlib, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter

SITE = '/home/claude/blockscend.github.io'
SOC = SITE + '/_social'
OUT = SOC + '/media2/'
CLIPS = '/home/claude/cap/clips/'
WORK = '/home/claude/cap/work/'
PROJ = '/home/claude/agents/integrado'
LILITA = PROJ + '/assets/fonts/LilitaOne-Regular.ttf'
NUNITO = PROJ + '/assets/fonts/Nunito.ttf'
LOGO = PROJ + '/assets/ui/logo_gold.png'
ICON = PROJ + '/assets/icon_1024.png'
TRAILER = SITE + '/midia/blockscend_trailer.mp4'
W, H, FPS = 1080, 1920, 30
INK = (20, 14, 46)
os.makedirs(OUT, exist_ok=True)
os.makedirs(WORK, exist_ok=True)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(' '.join(cmd))
        print(r.stderr[-3000:])
        raise SystemExit(1)
    return r


def font(size, f=LILITA):
    return ImageFont.truetype(f, size)


def fit_font(text, size, maxw, f=LILITA):
    while size > 20:
        ft = font(size, f)
        w = max(ft.getbbox(l)[2] for l in text.split('\n'))
        if w <= maxw:
            return ft, size
        size -= 4
    return font(size, f), size


def rrect(d, box, r, fill, outline=None, width=0):
    d.rounded_rectangle(box, r, fill=fill, outline=outline, width=width)


def draw_text(img, text, cy, size=120, color='#FFFFFF', stroke=None, maxw=920, shadow=True,
              box=None, box_pad=(36, 22), rot=0, cx=None, f=LILITA, spacing=0.08):
    """Texto centralizado (várias linhas) com contorno grosso e sombra; box = cor de fundo (sticker)."""
    cx = W // 2 if cx is None else cx
    ft, size = fit_font(text, size, maxw, f)
    lines = text.split('\n')
    lh = int(size * (1.0 + spacing))
    sw = stroke if stroke is not None else max(6, size // 10)
    layer = Image.new('RGBA', img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    total = lh * len(lines)
    y0 = cy - total // 2
    widths = [ft.getbbox(l)[2] for l in lines]
    if box:
        bw = max(widths) + box_pad[0] * 2
        bx0 = cx - bw // 2
        rrect(d, (bx0, y0 - box_pad[1], bx0 + bw, y0 + total + box_pad[1]), 28, fill=box)
    if shadow:
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
        sd = ImageDraw.Draw(sh)
        for i, l in enumerate(lines):
            sd.text((cx - widths[i] // 2, y0 + i * lh + max(6, size // 12)), l, font=ft, fill=(10, 6, 30, 170),
                    stroke_width=sw, stroke_fill=(10, 6, 30, 170))
        sh = sh.filter(ImageFilter.GaussianBlur(4))
        layer = Image.alpha_composite(sh, layer)
        d = ImageDraw.Draw(layer)
    for i, l in enumerate(lines):
        d.text((cx - widths[i] // 2, y0 + i * lh), l, font=ft, fill=color,
               stroke_width=sw if not box else 0, stroke_fill=INK)
    if rot:
        layer = layer.rotate(rot, resample=Image.BICUBIC, center=(cx, cy))
    img.alpha_composite(layer)
    return img


def overlay_png(name, items, size=(W, H)):
    """items: lista de dicts para draw_text (ou ('img', path, (x,y,w)))."""
    img = Image.new('RGBA', size, (0, 0, 0, 0))
    for it in items:
        if isinstance(it, tuple) and it[0] == 'img':
            _, p, (x, y, w) = it
            im = Image.open(p).convert('RGBA')
            im = im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
            img.alpha_composite(im, (int(x - w / 2), int(y)))
        elif isinstance(it, tuple) and it[0] == 'grad':
            # degradê escuro para legibilidade (y0, y1, alfa máx, de cima?)
            _, y0, y1, amax = it
            g = Image.new('L', (1, y1 - y0))
            for yy in range(y1 - y0):
                k = yy / max(1, (y1 - y0 - 1))
                g.putpixel((0, yy), int(amax * (1 - k) if y0 < size[1] / 2 else amax * k))
            g = g.resize((size[0], y1 - y0))
            dark = Image.new('RGBA', (size[0], y1 - y0), (8, 6, 28, 255))
            dark.putalpha(g)
            img.alpha_composite(dark, (0, y0))
        else:
            draw_text(img, **it)
    p = WORK + name + '.png'
    img.save(p)
    return p


def seg(name, clip, start, dur, overlays=(), speed=1.0, zoom=1.0, zoom_to=None, flash=False, eq=None,
        reverse=False, src_override=None):
    """Recorta um trecho do clipe (720x1280) e devolve um segmento 1080x1920 com textos.
    overlays: lista de (png, a, b) em segundos do segmento."""
    src = src_override or (CLIPS + clip + '.avi')
    srclen = dur * speed
    ins = ['-ss', '%.3f' % start, '-t', '%.3f' % (srclen + 0.2), '-i', src]
    v = '[0:v]setpts=PTS-STARTPTS'
    if reverse:
        v += ',trim=0:%.3f,reverse' % srclen
    v += ',setpts=PTS/%.4f,fps=30' % speed
    v += ',scale=1080:1920:flags=lanczos'
    if zoom_to is not None:
        # empurrão de câmera (push-in) suave
        z0, z1 = zoom, zoom_to
        nfr = max(1, int(dur * 30))
        v += (",zoompan=z='%f+(%f-%f)*min(in/%d,1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30"
              % (z0, z1, z0, nfr))
    elif zoom != 1.0:
        v += ',scale=%d:%d,crop=1080:1920' % (int(1080 * zoom) // 2 * 2, int(1920 * zoom) // 2 * 2)
    if eq:
        v += ',eq=' + eq
    v += ',tpad=stop_mode=clone:stop_duration=3,trim=0:%.3f,setpts=PTS-STARTPTS,format=yuv420p[b0]' % dur
    last = 'b0'
    for i, (png, a, b) in enumerate(overlays):
        ins += ['-loop', '1', '-framerate', '30', '-t', '%.3f' % (dur + 0.1), '-i', png]
        v += ';[%d:v]format=rgba,fade=in:st=%.3f:d=0.12:alpha=1[o%d]' % (i + 1, a, i)
        v += ";[%s][o%d]overlay=0:0:enable='between(t,%.3f,%.3f)'[b%d]" % (last, i, a, b, i + 1)
        last = 'b%d' % (i + 1)
    if flash:
        v += ";[%s]fade=in:st=0:d=0.18:color=white[bf]" % last
        last = 'bf'
    out = WORK + name + '.mp4'
    run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', v, '-map', '[%s]' % last, '-t', '%.3f' % dur,
                                                 '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16',
                                                 '-pix_fmt', 'yuv420p', '-r', '30', out])
    return out


def still_seg(name, png_bg, dur, overlays=(), zoom=(1.0, 1.06)):
    """Segmento a partir de uma imagem 1080x1920 com zoom lento."""
    ins = ['-loop', '1', '-framerate', '30', '-t', '%.3f' % (dur + 0.1), '-i', png_bg]
    z0, z1 = zoom
    v = ("[0:v]scale=2160:3840,zoompan=z='%f+(%f-%f)*on/%d':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30,"
         "format=yuv420p[b0]" % (z0, z1, z0, int(dur * 30)))
    last = 'b0'
    for i, (png, a, b) in enumerate(overlays):
        ins += ['-loop', '1', '-framerate', '30', '-t', '%.3f' % (dur + 0.1), '-i', png]
        v += ';[%d:v]format=rgba,fade=in:st=%.3f:d=0.15:alpha=1[o%d]' % (i + 1, a, i)
        v += ";[%s][o%d]overlay=0:0:enable='between(t,%.3f,%.3f)'[b%d]" % (last, i, a, b, i + 1)
        last = 'b%d' % (i + 1)
    out = WORK + name + '.mp4'
    run(['ffmpeg', '-v', 'error', '-y'] + ins + ['-filter_complex', v, '-map', '[%s]' % last, '-t', '%.3f' % dur,
                                                 '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '16',
                                                 '-pix_fmt', 'yuv420p', '-r', '30', out])
    return out


def frame_of(clip, t, path):
    run(['ffmpeg', '-v', 'error', '-y', '-ss', '%.3f' % t, '-i', CLIPS + clip + '.avi', '-frames:v', '1',
         '-q:v', '2', path])
    return path


def end_card(name, bg_clip, bg_t, dur=2.2, line='GRÁTIS NA\nPLAY STORE', sub='link na bio'):
    """Card final: fundo de gameplay desfocado + logo + chamada."""
    f = frame_of(bg_clip, bg_t, WORK + name + '_bg.jpg')
    bg = Image.open(f).convert('RGB').resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(18))
    dark = Image.new('RGB', (W, H), (10, 8, 34))
    bg = Image.blend(bg, dark, 0.45).convert('RGBA')
    # brilho radial atrás do logo
    glow = Image.new('L', (W, H), 0)
    gd = ImageDraw.Draw(glow)
    gd.ellipse((90, 380, 990, 1160), fill=150)
    glow = glow.filter(ImageFilter.GaussianBlur(120))
    col = Image.new('RGBA', (W, H), (255, 200, 80, 255))
    col.putalpha(glow)
    bg.alpha_composite(col)
    bp = WORK + name + '_card.png'
    bg.save(bp)
    logo = overlay_png(name + '_logo', [('img', LOGO, (540, 470, 860))])
    cta = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(cta)
    # botão estilo loja
    rrect(d, (130, 1060, 950, 1330), 60, fill=(255, 216, 74, 255), outline=INK, width=10)
    draw_text(cta, line, 1195, size=104, color=INK, stroke=0, shadow=False, maxw=760)
    draw_text(cta, sub, 1430, size=64, color='#FFFFFF', maxw=800)
    cp = WORK + name + '_cta.png'
    cta.save(cp)
    return still_seg(name, bp, dur, [(logo, 0.0, dur), (cp, 0.35, dur)], zoom=(1.0, 1.05))


def concat(name, segs, music_start=0.0, music_vol=0.55, max_mb=3.4, audio=True):
    lst = WORK + name + '_list.txt'
    with open(lst, 'w') as fh:
        for s in segs:
            fh.write("file '%s'\n" % s)
    joined = WORK + name + '_joined.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined])
    dur = float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', joined]).stdout)
    abr = 64 if audio else 0
    vbr = int((max_mb * 8 * 1024 * 1024 * 0.96) / dur / 1000) - abr
    vbr = min(vbr, 6000)
    out = OUT + name + '.mp4'
    passlog = WORK + name + '_pass'
    base = ['ffmpeg', '-v', 'error', '-y', '-i', joined]
    if audio:
        base += ['-ss', '%.2f' % music_start, '-i', TRAILER]
    vopt = ['-c:v', 'libx264', '-preset', 'veryfast', '-b:v', '%dk' % vbr, '-maxrate', '%dk' % int(vbr * 1.6),
            '-bufsize', '%dk' % (vbr * 2), '-pix_fmt', 'yuv420p', '-r', '30', '-g', '60', '-movflags', '+faststart']
    run(base + ['-map', '0:v'] + vopt + ['-pass', '1', '-passlogfile', passlog, '-an', '-f', 'mp4', '/dev/null'])
    cmd = base + ['-map', '0:v'] + vopt + ['-pass', '2', '-passlogfile', passlog]
    if audio:
        # trilha do trailer em volume moderado, com fade no fim (laço se o vídeo for maior)
        cmd = ['ffmpeg', '-v', 'error', '-y', '-i', joined, '-stream_loop', '2', '-ss', '%.2f' % music_start, '-i', TRAILER,
               '-map', '0:v', '-map', '1:a'] + vopt + ['-pass', '2', '-passlogfile', passlog,
               '-af', 'volume=%.2f,afade=t=in:d=0.3,afade=t=out:st=%.2f:d=0.8' % (music_vol, dur - 0.8),
               '-c:a', 'aac', '-b:a', '64k', '-t', '%.3f' % dur]
    run(cmd + [out])
    return out, dur, os.path.getsize(out)
