"""História da Ester, parte 2 (plano aberto no parque) - versão enriquecida.
uso: python3 -I build_part2.py plan|render
"""
import json, subprocess, sys, os, re

S = os.path.dirname(os.path.abspath(__file__))
SRC = f"{S}/src3/video3.mp4"
FONTS = f"{S}/fonts2"
WK = f"{S}/work3"
GFX = f"{WK}/gfx"
W = f"{WK}/hist"
os.makedirs(W, exist_ok=True)
FPS = 30
DIS = 6

CARVAO, OSSO, PETROLEO, CINZA, COBRE_CLARO = "&H001B1C1A", "&H00E6EFF3", "&H00423F17", "&H00A3AEB5", "&H005C8AD0"
COBRE = "&H00456BA8"

SEGS = json.load(open(f"{WK}/transcript.json"))
ASSETS = json.load(open(f"{WK}/assets.json"))
PUNCT = re.compile(r"^(\W*)(.*?)(\W*)$", re.U)

# fim limpo: a gravação termina em "...não é tão fácil assim, mas..." -> corta depois de "assim,"
END_T = 629.92
_last = SEGS[-1]
_last["words"] = [w for w in _last["words"] if w["s"] < END_T]
_last["end"] = END_T

SIMPLE = {"esther": "Ester"}
TIMED = [(33.5, 34.0, "lejadinha", "aleijadinha"), (119.9, 120.2, "alejadinha", "aleijadinha"),
         (47.8, 48.0, "isso", ""), (47.95, 48.2, "é", ""), (190.7, 191.0, "se", "ser"),
         (234.6, 235.0, "interessei", "entristecia"), (295.5, 295.8, "ster", "Ester"),
         (302.4, 302.7, "aí", ""), (302.7, 302.9, "que", ""), (302.9, 303.0, "a", ""),
         (303.0, 303.3, "tinha", "quietinha"), (401.5, 401.8, "tenho", "Tem")]
EXTRA_CUTS = [(0.5, 1.7)]  # hesitação depois de "quando"

def tok(w): return PUNCT.match(w["w"].strip()).group(2).lower()

def fix_word(w):
    pre, core, post = PUNCT.match(w["w"].strip()).groups(); low = core.lower()
    for a, b, t_, rep in TIMED:
        if a <= w["s"] <= b and low == t_:
            return (pre + rep + post).strip() if rep else ""
    if low in SIMPLE: return pre + SIMPLE[low] + post
    return w["w"].strip()

def snap(t): return round(t * FPS) / FPS

ZOOMS = [(1.60, 1.70), (2.00, 2.00), (1.70, 1.85), (2.10, 2.10)]
FOCUS = (990, 370)

def silences():
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{WK}/audio.wav", "-af", "silencedetect=n=-38dB:d=0.9",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    res, st = [], None
    for l in out.splitlines():
        m = re.search(r"silence_start: ([\d.]+)", l)
        if m: st = float(m.group(1))
        m = re.search(r"silence_end: ([\d.]+)", l)
        if m and st is not None: res.append((st, float(m.group(1)))); st = None
    return res

def cut_intervals():
    base = [(a + 0.28, b - 0.22) for a, b in silences() if a < END_T and b - a - 0.5 >= 0.4]
    start, end = 0.0, END_T + 0.30
    while True:  # não corta pausas se sobrarem fragmentos curtos (fala lenta, emocionada)
        cuts = sorted(base + EXTRA_CUTS)
        pts = [start] + [x for c in cuts for x in c] + [end]
        pieces = [(pts[i], pts[i + 1]) for i in range(0, len(pts), 2)]
        short = [k for k, (a, b) in enumerate(pieces) if b - a < 3.0 and not (k == 0 and EXTRA_CUTS)]
        if not short: return cuts
        k = short[0]; removed = False
        for cand in ([cuts[k]] if k < len(cuts) else []) + ([cuts[k - 1]] if k > 0 else []):
            if cand in base: base.remove(cand); removed = True; break
        if not removed: return cuts

def build_timeline():
    cuts = cut_intervals()
    start, end = 0.0, END_T + 0.30
    pieces, cur = [], start
    for a, b in cuts:
        if a > end: break
        pieces.append((cur, a)); cur = b
    pieces.append((cur, end))
    pieces = [(snap(a), snap(b)) for a, b in pieces if b - a > 0.3]
    bounds = sorted({snap(s["end"]) for s in SEGS})
    tl = [dict(kind="card", dur=3.4, text=("A HISTÓRIA DA ESTER", "parte 2: a escola e a casca"))]
    zi = 0
    for a, b in pieces:
        pts = [a] + [t for t in bounds if a + 7.0 <= t <= b - 5.0] + [b]
        merged = [pts[0]]
        for t in pts[1:]:
            if t - merged[-1] >= 7.0 or t == pts[-1]: merged.append(t)
        if len(merged) > 2 and merged[-1] - merged[-2] < 4.0: merged.pop(-2)
        for k in range(len(merged) - 1):
            tl.append(dict(kind="clip", i=merged[k], o=merged[k + 1], cut=(k == 0), zoom=ZOOMS[zi % 4])); zi += 1
    tl.append(dict(kind="card", dur=4.5, text=("A HISTÓRIA CONTINUA", "se ela tocou você, conta nos comentários")))
    t = 0.0
    for it in tl:
        it["t0"] = t
        d = it["dur"] if it["kind"] == "card" else it["o"] - it["i"]
        it["d"] = round(d * FPS) / FPS; t += it["d"]
    for k, it in enumerate(tl):
        if it["kind"] != "clip": continue
        prev = tl[k - 1] if k > 0 else None; nxt = tl[k + 1] if k + 1 < len(tl) else None
        it["fi"] = 0.35 if (prev and prev["kind"] == "card") else 0.0
        it["fo"] = 0.35 if (nxt and nxt["kind"] == "card") else 0.0
        it["dis_out"] = bool(nxt and nxt["kind"] == "clip" and nxt["cut"] and it["d"] >= 1.5 and nxt["d"] >= 1.5)
    return tl, t

def src_to_out(tl, ts):
    for it in tl:
        if it["kind"] == "clip" and it["i"] - 1e-6 <= ts <= it["o"] + 1e-6:
            return it["t0"] + (ts - it["i"])
    nxt = [it for it in tl if it["kind"] == "clip" and it["i"] > ts]
    return nxt[0]["t0"] if nxt else None

def in_clip(tl, ts):
    return any(it["kind"] == "clip" and it["i"] - 1e-6 <= ts <= it["o"] + 1e-6 for it in tl)

def make_vf(it, toff=0.0):
    z0, z1 = it["zoom"]; cx, cy = FOCUS; zm = (z0 + z1) / 2
    Z = f"({z0}+({z1}-{z0})*min((t+{toff:.4f})/{it['d']:.4f},1))"
    ax = min(max((cx * zm - 960) / (1920 * (zm - 1)), 0), 1)
    ay = min(max((cy * zm - 540) / (1080 * (zm - 1)), 0), 1)
    return (f"fps={FPS},scale=w='trunc(1920*{Z}/2)*2':h='trunc(1080*{Z}/2)*2':eval=frame:flags=bicubic,"
            f"crop=1920:1080:x='(iw-1920)*{ax:.3f}':y='(ih-1080)*{ay:.3f}',"
            "eq=contrast=1.04:saturation=1.06:gamma=0.98,unsharp=5:5:0.5,vignette=angle=PI/3.6:eval=init")

def run(cmd):
    if os.environ.get("REUSE") and cmd[-1].startswith(W) and os.path.exists(cmd[-1]): return
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(" ".join(cmd)[:500]); print(r.stderr[-2500:]); sys.exit(1)

def ts_ass(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def ts_srt(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"

def find_phrase(words, start_toks, end_toks, after):
    n = len(start_toks)
    for i, w in enumerate(words):
        if w["s"] < after: continue
        if [tok(x) for x in words[i:i + n]] == start_toks:
            m = len(end_toks)
            for j in range(i, min(i + 40, len(words))):
                if [tok(x) for x in words[j:j + m]] == end_toks:
                    return words[i]["s"], words[j + m - 1]["e"]
    return None

def overlay_events(tl):
    words = [w for s in SEGS for w in s["words"]]
    ev, lt_iv = [], []
    for i, c in enumerate(ASSETS["chapters"]):
        o = src_to_out(tl, c["t"] if c["t"] > 0 else 0.01)
        if o is None: continue
        st = o + 0.3; ev.append((f"{GFX}/lt_{i:02d}.png", st, 4.4, "lt")); lt_iv.append((st, st + 4.4))
    for i, q in enumerate(ASSETS["quotes"]):
        r = find_phrase(words, q["start"], q["end"], q["after"])
        if not r: print("frase não encontrada:", q["text"]); continue
        a = src_to_out(tl, r[0]); b = src_to_out(tl, r[1]); st = a
        for x, y in lt_iv:
            if x - 0.3 <= st <= y + 0.1: st = y + 0.3
        dur = min(max(b + 0.9 - st, 4.6), 8.0)
        ev.append((f"{GFX}/q_{i:02d}.png", st, dur, "q"))
    return sorted(ev, key=lambda e: e[1])

def plan():
    tl, total = build_timeline()
    clips = [i for i in tl if i["kind"] == "clip"]
    print(f"{len(tl)} itens, {len(clips)} clipes, {sum(1 for i in clips if i['cut'])} trechos, "
          f"duração {total:.1f}s, dissolves {sum(1 for i in clips if i['dis_out'])}")
    for it in tl:
        if it["kind"] == "clip":
            print(f"  out {it['t0']:7.1f}  src {it['i']:7.2f}-{it['o']:7.2f} ({it['d']:5.1f}s) {it['zoom']} {'CUT' if it['cut'] else ''}")
    for png, st, dur, kind in overlay_events(tl):
        print(f"  {kind:2} {st:7.1f}s +{dur:.1f} {os.path.basename(png)}")

def render():
    tl, total = build_timeline()
    segs = []
    for k, it in enumerate(tl):
        seg = f"{W}/v{k:03d}.mp4"
        if it["kind"] == "card":
            n = int(round(it["d"] * FPS))
            fade = f"fade=t=in:st=0:d=0.4:color=0x1A1C1B,fade=t=out:st={it['d']-0.4:.3f}:d=0.4:color=0x1A1C1B"
            run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", f"{GFX}/card_bg.png",
                 "-vf", f"format=yuv420p,{fade}", "-frames:v", str(n), "-c:v", "libx264", "-preset", "fast",
                 "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), seg])
            segs.append(seg); continue
        n = int(round(it["d"] * FPS)); n_main = n - (DIS if it["dis_out"] else 0)
        vf = make_vf(it)
        if it["fi"]: vf += f",fade=t=in:st=0:d={it['fi']}:color=0x1A1C1B"
        if it["fo"]: vf += f",fade=t=out:st={it['d']-it['fo']:.4f}:d={it['fo']}:color=0x1A1C1B"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{it['i']:.4f}", "-i", SRC, "-an", "-vf", vf,
             "-frames:v", str(n_main), "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p",
             "-r", str(FPS), seg])
        segs.append(seg)
        if it["dis_out"]:
            B = tl[k + 1]; tseg = f"{W}/t{k:03d}.mp4"
            fg = (f"[0:v]{make_vf(it, toff=it['d'] - DIS / FPS)},setpts=PTS-STARTPTS[a];"
                  f"[1:v]{make_vf(B)},setpts=PTS-STARTPTS[b];[a][b]blend=all_expr='A*(1-T*5)+B*(T*5)'[o]")
            run(["ffmpeg", "-v", "error", "-y", "-ss", f"{it['o'] - DIS / FPS:.4f}", "-i", SRC,
                 "-ss", f"{B['i']:.4f}", "-i", SRC, "-filter_complex", fg, "-map", "[o]", "-frames:v", str(DIS),
                 "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), tseg])
            segs.append(tseg)
    open(f"{W}/vlist.txt", "w").write("".join(f"file '{s}'\n" for s in segs))

    # ---- áudio montado à parte ----
    pieces, cur = [], None
    for it in tl:
        if it["kind"] == "card":
            if cur: pieces.append(cur); cur = None
            pieces.append(("silence", it["d"]))
        else:
            if cur and not it["cut"] and abs(cur[1] - it["i"]) < 1e-4: cur[1] = it["o"]
            else:
                if cur: pieces.append(cur)
                cur = [it["i"], it["o"]]
    if cur: pieces.append(cur)
    fg, labels = [], []
    for k, p in enumerate(pieces):
        if p[0] == "silence": fg.append(f"aevalsrc=0:d={p[1]:.4f}:s=48000:c=stereo[a{k}]")
        else:
            d = p[1] - p[0]
            fg.append(f"[0:a]atrim=start={p[0]:.4f}:end={p[1]:.4f},asetpts=PTS-STARTPTS,"
                      f"afade=t=in:st=0:d=0.03,afade=t=out:st={d-0.06:.4f}:d=0.06[a{k}]")
        labels.append(f"[a{k}]")
    fg.append("".join(labels) + f"concat=n={len(pieces)}:v=0:a=1,highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=9[out]")
    run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fg), "-map", "[out]",
         "-ar", "48000", "-c:a", "pcm_s16le", f"{W}/audio.wav"])

    # ---- legendas ----
    cutz = cut_intervals()
    words = []
    for s in SEGS:
        for w in s["words"]:
            txt = fix_word(w)
            if not txt: continue
            mid = (w["s"] + w["e"]) / 2
            if not in_clip(tl, mid): continue
            o = src_to_out(tl, mid)
            words.append((txt, o - (mid - w["s"]), o + (w["e"] - mid)))
    groups, cur = [], []
    for it_ in words:
        if cur and (len(cur) >= 6 or sum(len(x[0]) + 1 for x in cur) > 34 or it_[1] - cur[-1][2] > 0.5
                    or re.search(r"[.?!]$", cur[-1][0])):
            groups.append(cur); cur = []
        cur.append(it_)
    if cur: groups.append(cur)
    cap_ev, srt = [], []
    for gi, g in enumerate(groups):
        g_end = g[-1][2] + 0.3
        if gi + 1 < len(groups): g_end = min(g_end, groups[gi + 1][0][1])
        srt.append((g[0][1], g_end, " ".join(x[0] for x in g)))
        for j, (txt, st, en) in enumerate(g):
            en = g[j + 1][1] if j + 1 < len(g) else g_end
            if en - st < 0.04: continue
            line = " ".join(("{\\c" + COBRE_CLARO + "&}" + t + "{\\c" + OSSO + "&}") if m == j else t
                            for m, (t, _, _) in enumerate(g))
            cap_ev.append((st, en, line))
    ass = f"{W}/subs.ass"
    with open(ass, "w") as f:
        f.write(f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Archivo SemiBold,54,{OSSO},{OSSO},&H331B1C1A,&H331B1C1A,-1,0,0,0,100,100,0,0,3,16,0,2,200,200,62,1
Style: CardT,Archivo SemiBold ExtraBold,118,{OSSO},{OSSO},{CARVAO},{CARVAO},0,0,0,0,100,100,2,0,1,0,0,5,120,120,0,1
Style: CardS,Source Serif 4,52,{CINZA},{CINZA},{CARVAO},{CARVAO},0,-1,0,0,100,100,0,0,1,0,0,5,160,160,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""")
        for st, en, txt in cap_ev:
            f.write(f"Dialogue: 0,{ts_ass(st)},{ts_ass(en)},Cap,,0,0,0,,{txt}\n")
        for it in tl:
            if it["kind"] != "card": continue
            a, b2 = it["text"]; st, en = it["t0"], it["t0"] + it["d"]
            f.write(f"Dialogue: 1,{ts_ass(st)},{ts_ass(en)},CardT,,0,0,0,,{{\\move(960,488,960,470,150,950)\\fad(450,350)}}{a}\n")
            f.write(f"Dialogue: 1,{ts_ass(st)},{ts_ass(en)},CardT,,0,0,0,,{{\\an5\\pos(960,568)\\p1\\bord0\\shad0\\c{COBRE}&\\fscx0\\t(250,1100,\\fscx100)\\fad(150,350)}}m -150 0 l 150 0 l 150 6 l -150 6\n")
            f.write(f"Dialogue: 1,{ts_ass(st)},{ts_ass(en)},CardS,,0,0,0,,{{\\pos(960,650)\\fad(900,350)}}{b2}\n")

    evs = overlay_events(tl)
    out = f"{WK}/out_parte2.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/vlist.txt", "-i", f"{W}/audio.wav"]
    for png, st, dur, kind in evs:
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", png]
    fgv = ["[0:v]format=yuv420p[b0]"]
    for j, (png, st, dur, kind) in enumerate(evs):
        idx = j + 2
        xe = (f"-70*pow(1-min(max((t-{st:.3f})/0.6,0),1),3)" if kind == "lt"
              else f"-34*pow(1-min(max((t-{st:.3f})/0.9,0),1),3)")
        fgv.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.55:alpha=1,fade=t=out:st={dur-0.55:.3f}:d=0.55:alpha=1,"
                   f"setpts=PTS+{st:.3f}/TB[o{j}]")
        fgv.append(f"[b{j}][o{j}]overlay=x='{xe}':y=0:eof_action=pass:format=yuv420[b{j+1}]")
    fgv.append(f"[b{len(evs)}]ass={ass}:fontsdir={FONTS}[vout]")
    cmd += ["-filter_complex", ";".join(fgv), "-map", "[vout]", "-map", "1:a",
            "-c:v", "libx264", "-preset", "medium", "-crf", "22", "-maxrate", "9M", "-bufsize", "18M",
            "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out]
    run(cmd)
    chapters = []
    for c in ASSETS["chapters"]:
        o = src_to_out(tl, c["t"] if c["t"] > 0 else 0.01)
        if o is not None: chapters.append((o, c["title"]))
    with open(f"{WK}/parte2_capitulos.txt", "w") as f:
        f.write("0:00 Início\n")
        for o, n in chapters[1:]: f.write(f"{int(o // 60)}:{int(o % 60):02d} {n}\n")
    with open(f"{WK}/parte2.srt", "w") as f:
        for i, (st, en, tx) in enumerate(srt, 1): f.write(f"{i}\n{ts_srt(st)} --> {ts_srt(en)}\n{tx}\n\n")
    print(f"{out}: {total:.1f}s, {len(evs)} overlays, {len(cap_ev)} cap events")

if __name__ == "__main__":
    {"plan": plan, "render": render}[sys.argv[1]]()
