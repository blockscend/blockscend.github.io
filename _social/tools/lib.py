import os, subprocess, json, hashlib

SITE = '/home/claude/blockscend.github.io'
MID = SITE + '/midia/'
IMG = SITE + '/img/'
OUT = SITE + '/_social/media/'
TMP = '/tmp/bsw/seg/'
TXT = '/tmp/bsw/txt/'
FONT = '/tmp/bsw/fonts/lilita-one.ttf'
W, H, FPS = 1080, 1920, 30
os.makedirs(TMP, exist_ok=True); os.makedirs(TXT, exist_ok=True); os.makedirs(OUT, exist_ok=True)

TRAILER = MID + 'blockscend_trailer.mp4'
# trailer sections (seconds)
T = {'topo': (0.0, 2.4), 'pule': (2.45, 4.7), 'lava': (4.8, 7.2), 'corrente': (7.3, 9.7),
     'corrida': (9.75, 12.15), 'final': (12.2, 15.8)}
WORLD = {1: 'Pastel', 2: 'Cristal', 3: 'Selva', 4: 'Dourada', 5: 'Orbital', 6: 'Cyber', 7: 'Forja'}
WFILE = {1: '1-pastel', 2: '2-cristal', 3: '3-selva', 4: '4-dourada', 5: '5-orbital', 6: '6-cyber', 7: '7-forja'}

COL = {'w': 'white', 'y': '#FFD23F', 'c': '#5FE0FF', 'p': '#FF7EB6', 'g': '#7CFF8A', 'o': '#FF9A3C'}


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(' '.join(cmd)); print(r.stderr[-3000:]); raise SystemExit(1)


def tfile(s):
    h = hashlib.md5(s.encode()).hexdigest()[:12]
    p = TXT + h + '.txt'
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)
    return p


def alpha(a, b):
    return ("if(lt(t,{a}),0,if(lt(t,{a}+0.25),(t-{a})/0.25,if(lt(t,{b}-0.2),1,if(lt(t,{b}),({b}-t)/0.2,0))))"
            .format(a=a, b=b))


def drawtexts(texts, dur):
    """texts: list of dicts {t:str (lines with \n), y:int (center of first line), s:size, c:color key,
    a:start, b:end, box:bool}"""
    out = []
    for tx in texts:
        s = tx.get('s', 96)
        a = tx.get('a', 0.0); b = tx.get('b', dur)
        col = COL.get(tx.get('c', 'w'), tx.get('c', 'w'))
        box = tx.get('box', False)
        lines = tx['t'].split('\n')
        lh = int(s * 1.25)
        for i, ln in enumerate(lines):
            y = tx['y'] + i * lh
            f = ("drawtext=fontfile={font}:textfile={tf}:expansion=none:fontsize={s}:fontcolor={c}:"
                 "x=(w-text_w)/2:y={y}-text_h/2:alpha='{al}'").format(
                font=FONT, tf=tfile(ln), s=s, c=col, y=y, al=alpha(a, b))
            if box:
                f += ":box=1:boxcolor=#141B33@0.72:boxborderw=22"
            else:
                bw = max(4, int(s / 11))
                f += ":borderw={bw}:bordercolor=#141B33:shadowx=0:shadowy={sy}:shadowcolor=#141B33@0.6".format(
                    bw=bw, sy=int(s / 14))
            out.append(f)
    return out


def enc_seg(args_in, fc, name, dur):
    out = TMP + name + '.mp4'
    cmd = ['ffmpeg', '-v', 'error', '-y'] + args_in + ['-filter_complex', fc, '-map', '[v]', '-t', '%.3f' % dur,
                                                      '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15',
                                                      '-pix_fmt', 'yuv420p', '-r', str(FPS), out]
    run(cmd)
    return out


def finish(chain, texts, dur):
    parts = [chain, 'fps=%d' % FPS, 'scale=%d:%d' % (W, H), 'setsar=1'] + drawtexts(texts, dur) + ['format=yuv420p']
    return ','.join(p for p in parts if p)


# ---------- segment kinds ----------
def seg_trailer(name, sec, texts=(), clean=True, speed=1.0, dur=None, start_off=0.0, reverse=False, zoom=False):
    ss, to = T[sec] if isinstance(sec, str) else sec
    ss += start_off
    srclen = to - ss
    d = dur or srclen / speed
    v = '[0:v]trim=0:%.3f,setpts=PTS-STARTPTS' % srclen
    if clean:
        v += ',crop=810:1440:135:480'
    if zoom:
        v += ',scale=1188:2112,crop=1080:1920:54:96'
    if reverse:
        v += ',reverse'
    v += ',setpts=PTS/%.4f' % speed
    v += ',tpad=stop_mode=clone:stop_duration=5'
    fc = finish(v, list(texts), d) + '[v]'
    return enc_seg(['-ss', '%.3f' % ss, '-t', '%.3f' % (srclen + 0.1), '-i', TRAILER], fc, name, d)


def seg_clip(name, mode, texts=(), speed=1.0, loops=1, boomerang=False, dur=None, darken=0.0):
    src = MID + 'modo_%s.mp4' % mode
    srclen = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                                  capture_output=True, text=True).stdout)
    base = '[0:v]setpts=PTS-STARTPTS'
    if boomerang:
        base += ',split[f][r];[r]reverse[rr];[f][rr]concat=n=2:v=1[bm];[bm]'
        srclen *= 2
        base += 'null'
    # loop by -stream_loop not compatible with reverse; use loop filter on frames
    nfr = int(round(srclen * 30))
    total = srclen * loops / speed
    d = dur or total
    v = base + ',fps=30,loop=%d:%d:0,setpts=N/30/TB,setpts=PTS/%.4f' % (loops - 1, nfr + 2, speed)
    v += ',tpad=stop_mode=clone:stop_duration=10,split[a][b];'
    v += '[a]scale=1536:1920,crop=1080:1920,boxblur=24:3,eq=brightness=%.2f:saturation=1.2[bg];' % (-0.12 - darken)
    v += '[b]crop=432:504:0:36,scale=1080:1260:flags=lanczos[fg];[bg][fg]overlay=0:330'
    fc = finish(v, list(texts), d) + '[v]'
    return enc_seg(['-i', src], fc, name, d)


def seg_world(name, w, texts=(), dur=3.0, style='bleed', direction=1):
    src = IMG + 'mundos/%s.webp' % WFILE[w]
    if style == 'bleed':
        # full-bleed vertical with horizontal pan
        a, b = (700, 1633) if direction > 0 else (1633, 700)
        v = ("[0:v]scale=3413:1920:flags=lanczos,crop=1080:1920:x='%d+(%d)*t/%.3f':y=0" % (a, b - a, dur))
    else:
        # crisp card on blurred background with slow zoom
        v = ("[0:v]split[a][b];[a]scale=3413:1920,crop=1080:1920,boxblur=30:3,eq=brightness=-0.15[bg];"
             "[b]scale=2160:1215,zoompan=z='1+0.0015*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x608:fps=30[fg];"
             "[bg][fg]overlay=0:656")
    fc = finish(v, list(texts), dur) + '[v]'
    return enc_seg(['-loop', '1', '-framerate', '30', '-t', '%.3f' % (dur + 0.2), '-i', src], fc, name, dur)


def seg_portrait(name, img, texts=(), dur=3.0, zoom_in=True):
    src = IMG + img
    z = "1+0.0012*on" if zoom_in else "1.25-0.0012*on"
    v = ("[0:v]scale=2160:-1:flags=lanczos,crop=2160:3840:0:(ih-3840)/2,"
         "zoompan=z='%s':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30" % z)
    pre = '[0:v]scale=-2:3840:flags=lanczos,crop=2160:3840'
    v = pre + ",zoompan=z='%s':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30" % z
    fc = finish(v, list(texts), dur) + '[v]'
    return enc_seg(['-loop', '1', '-framerate', '30', '-t', '%.3f' % (dur + 0.2), '-i', src], fc, name, dur)


def seg_card(name, texts=(), dur=2.5, c0='#13246B', c1='#2B8BE6', logo=True, logo_y=520, logo_w=760):
    v = ("gradients=s=1080x1920:c0=%s:c1=%s:x0=0:y0=0:x1=1080:y1=1920:d=%.2f:speed=0.02:r=30[g];" % (c0, c1, dur + 1))
    if logo:
        v += "[0:v]scale=%d:-1[lg];[g][lg]overlay=(W-w)/2:%d-h/2" % (logo_w, logo_y)
    else:
        v += "[g]null"
    fc = finish(v, list(texts), dur) + '[v]'
    return enc_seg(['-loop', '1', '-framerate', '30', '-t', '%.3f' % (dur + 0.2), '-i', IMG + 'logo.webp'], fc, name, dur)


# ---------- final assembly ----------
def assemble(day, segs, audio='trailer', keep_audio_from=None, crf=25):
    lst = TMP + 'list_%s.txt' % day
    with open(lst, 'w') as f:
        for s in segs:
            f.write("file '%s'\n" % s)
    cat = TMP + 'cat_%s.mp4' % day
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', cat])
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', cat],
                               capture_output=True, text=True).stdout)
    out = OUT + '%s.mp4' % day
    budget_bits = 3.05 * 1024 * 1024 * 8
    abit = 64000 if audio else 0
    maxrate = int(budget_bits / dur - abit)
    maxrate = min(maxrate, 4000000)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', cat]
    if audio:
        cmd += ['-stream_loop', '-1', '-i', TRAILER]
        cmd += ['-filter_complex', '[1:a]atrim=0:%.3f,asetpts=PTS-STARTPTS,afade=t=in:d=0.3,afade=t=out:st=%.3f:d=1.0,volume=0.9[a]'
                % (dur, max(0, dur - 1.0)), '-map', '0:v', '-map', '[a]', '-c:a', 'aac', '-b:a', '64k', '-ac', '2']
    else:
        cmd += ['-map', '0:v', '-an']
    cmd += ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', str(crf), '-maxrate', str(maxrate), '-bufsize', str(maxrate),
            '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-movflags', '+faststart', '-t', '%.3f' % dur, out]
    run(cmd)
    sz = os.path.getsize(out)
    print('%s  %.1fs  %.2f MB' % (out, dur, sz / 1048576))
    return out, dur, sz
