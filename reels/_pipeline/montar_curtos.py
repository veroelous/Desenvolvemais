"""Vídeos curtos horizontais (16:9) a partir das partes 1 e 2 da história da Ester.
uso: python3 -I montar_curtos.py plan [IDs...] | render [IDs...]
Mesmo acabamento do modelo enriquecido: legenda palavra a palavra, dissolves, aproximação por frase,
frase em destaque quando cai dentro do trecho, tarja de título já no 1º quadro (serve de capa), cartão final.
"""
import json, subprocess, sys, os, re

S = os.path.dirname(os.path.abspath(__file__))
FONTS = f"{S}/fonts2"
OUTROOT = os.environ.get("CURTOS_OUT", "/home/user/Desenvolvemais/reels/curtos")
WK = f"{S}/curtos"
FPS, DIS = 30, 6
CARVAO, OSSO, PETROLEO, CINZA, COBRE_CLARO, COBRE = ("&H001B1C1A", "&H00E6EFF3", "&H00423F17",
                                                     "&H00A3AEB5", "&H005C8AD0", "&H00456BA8")
PUNCT = re.compile(r"^(\W*)(.*?)(\W*)$", re.U)
CLIPS = json.load(open(f"{WK}/clips.json"))

PARTS = {
 1: dict(src=f"{S}/src2/video2.mp4", dir=f"{S}/work2", zooms=[(1.00, 1.05), (1.14, 1.14), (1.05, 1.12), (1.20, 1.20)],
         focus=(900, 420), zstart=1, extra=[], end_t=None,
         simple={"esther": "Ester", "coero": "cueiro", "vôo": "vô", "tensão": "atenção", "chichingavam": "xingavam",
                 "massas": "más"},
         timed=[(136.5, 138.2, "que", ""), (267.9, 268.5, "ter", "ter ido"), (272.9, 273.35, "jogbo", ""),
                (273.28, 273.46, "de", ""), (273.40, 274.2, "cabal", "lá"), (342.9, 343.4, "ver", ""),
                (391.6, 391.9, "ser", "")]),
 2: dict(src=f"{S}/src3/video3.mp4", dir=f"{S}/work3", zooms=[(1.60, 1.70), (2.00, 2.00), (1.70, 1.85), (2.10, 2.10)],
         focus=(990, 370), zstart=2, extra=[(0.5, 1.7)], end_t=629.92,
         simple={"esther": "Ester"},
         timed=[(33.5, 34.0, "lejadinha", "aleijadinha"), (119.9, 120.2, "alejadinha", "aleijadinha"),
                (47.8, 48.0, "isso", ""), (47.95, 48.2, "é", ""), (190.7, 191.0, "se", "ser"),
                (234.6, 235.0, "interessei", "entristecia"), (295.5, 295.8, "ster", "Ester"),
                (302.4, 302.7, "aí", ""), (302.7, 302.9, "que", ""), (302.9, 303.0, "a", ""),
                (303.0, 303.3, "tinha", "quietinha"), (401.5, 401.8, "tenho", "Tem")]),
}
_cache = {}

def load(part):
    if part in _cache: return _cache[part]
    P = PARTS[part]
    segs = json.load(open(f"{P['dir']}/transcript.json"))
    if P["end_t"]:
        segs[-1]["words"] = [w for w in segs[-1]["words"] if w["s"] < P["end_t"]]; segs[-1]["end"] = P["end_t"]
    sil = []
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", f"{P['dir']}/audio.wav", "-af", "silencedetect=n=-38dB:d=0.9",
                          "-f", "null", "-"], capture_output=True, text=True).stderr
    st = None
    for l in out.splitlines():
        m = re.search(r"silence_start: ([\d.]+)", l)
        if m: st = float(m.group(1))
        m = re.search(r"silence_end: ([\d.]+)", l)
        if m and st is not None: sil.append((st, float(m.group(1)))); st = None
    assets = json.load(open(f"{P['dir']}/assets.json"))
    _cache[part] = (segs, sil, assets)
    return _cache[part]

def tok(w): return PUNCT.match(w["w"].strip()).group(2).lower()

def fix_word(P, w):
    pre, core, post = PUNCT.match(w["w"].strip()).groups(); low = core.lower()
    for a, b, t_, rep in P["timed"]:
        if a <= w["s"] <= b and low == t_:
            return (pre + rep + post).strip() if rep else ""
    if low in P["simple"]: return pre + P["simple"][low] + post
    return w["w"].strip()

def snap(t): return round(t * FPS) / FPS

def build_timeline(c):
    P = PARTS[c["part"]]; segs, sil, assets = load(c["part"])
    a0 = max(0.0, c["a"] - c.get("pre", 0.08)); b0 = c["b"] + 0.25
    base = [(x + 0.28, y - 0.22) for x, y in sil if x > a0 + 1 and y < b0 - 1 and y - x - 0.5 >= 0.4]
    extra = [e for e in P["extra"] if a0 <= e[0] and e[1] <= b0]
    while True:
        cuts = sorted(base + extra)
        pts = [a0] + [x for cc in cuts for x in cc] + [b0]
        pieces = [(pts[i], pts[i + 1]) for i in range(0, len(pts), 2)]
        short = [k for k, (x, y) in enumerate(pieces) if y - x < 3.0 and not (k == 0 and extra)]
        if not short: break
        k = short[0]; done = False
        for cand in ([cuts[k]] if k < len(cuts) else []) + ([cuts[k - 1]] if k > 0 else []):
            if cand in base: base.remove(cand); done = True; break
        if not done: break
    pieces = [(snap(x), snap(y)) for x, y in pieces if y - x > 0.3]
    bounds = sorted({snap(s["end"]) for s in segs})
    tl, zi = [], P["zstart"]
    for x, y in pieces:
        pts = [x] + [t for t in bounds if x + 7.0 <= t <= y - 5.0] + [y]
        merged = [pts[0]]
        for t in pts[1:]:
            if t - merged[-1] >= 7.0 or t == pts[-1]: merged.append(t)
        if len(merged) > 2 and merged[-1] - merged[-2] < 4.0: merged.pop(-2)
        for k in range(len(merged) - 1):
            tl.append(dict(kind="clip", i=merged[k], o=merged[k + 1], cut=(k == 0), zoom=P["zooms"][zi % 4])); zi += 1
    tl.append(dict(kind="card", dur=2.4, text=("A HISTÓRIA DA ESTER", f"parte {c['part']}: vídeo completo no canal")))
    t = 0.0
    for it in tl:
        it["t0"] = t; d = it["dur"] if it["kind"] == "card" else it["o"] - it["i"]
        it["d"] = round(d * FPS) / FPS; t += it["d"]
    for k, it in enumerate(tl):
        if it["kind"] != "clip": continue
        nxt = tl[k + 1] if k + 1 < len(tl) else None
        it["fo"] = 0.35 if (nxt and nxt["kind"] == "card") else 0.0
        it["dis_out"] = bool(nxt and nxt["kind"] == "clip" and nxt["cut"] and it["d"] >= 1.5 and nxt["d"] >= 1.5)
    return tl, t

def src_to_out(tl, ts):
    for it in tl:
        if it["kind"] == "clip" and it["i"] - 1e-6 <= ts <= it["o"] + 1e-6: return it["t0"] + (ts - it["i"])
    return None

def make_vf(P, it, toff=0.0):
    z0, z1 = it["zoom"]; cx, cy = P["focus"]; zm = (z0 + z1) / 2
    Z = f"({z0}+({z1}-{z0})*min((t+{toff:.4f})/{it['d']:.4f},1))"
    ax = min(max((cx * zm - 960) / (1920 * (zm - 1)), 0), 1) if zm != 1 else 0.5
    ay = min(max((cy * zm - 540) / (1080 * (zm - 1)), 0), 1) if zm != 1 else 0.5
    return (f"fps={FPS},scale=w='trunc(1920*{Z}/2)*2':h='trunc(1080*{Z}/2)*2':eval=frame:flags=bicubic,"
            f"crop=1920:1080:x='(iw-1920)*{ax:.3f}':y='(ih-1080)*{ay:.3f}',"
            "eq=contrast=1.04:saturation=1.07:gamma=0.98,unsharp=5:5:0.45,vignette=angle=PI/3.6:eval=init")

def run(cmd):
    if os.environ.get("REUSE") and cmd[-1].startswith(WK) and os.path.exists(cmd[-1]): return
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(" ".join(cmd)[:500]); print(r.stderr[-2500:]); sys.exit(1)

def ts_ass(t):
    t = max(t, 0); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def find_phrase(words, start_toks, end_toks, after):
    n = len(start_toks)
    for i, w in enumerate(words):
        if w["s"] < after: continue
        if [tok(x) for x in words[i:i + n]] == start_toks:
            m = len(end_toks)
            for j in range(i, min(i + 40, len(words))):
                if [tok(x) for x in words[j:j + m]] == end_toks: return words[i]["s"], words[j + m - 1]["e"]
    return None

def overlays(c, tl):
    segs, _, assets = load(c["part"]); words = [w for s in segs for w in s["words"]]
    gdir = PARTS[c["part"]]["dir"] + "/gfx"
    ev = [(f"{WK}/gfx/hl_{c['id']}.png", 0.0, 5.0, "hl")]
    for i, q in enumerate(assets["quotes"]):
        r = find_phrase(words, q["start"], q["end"], q["after"])
        if not r: continue
        a = src_to_out(tl, r[0]); b = src_to_out(tl, r[1])
        if a is None or b is None: continue
        st = max(a, 5.2)
        dur = min(max(b + 0.9 - st, 4.6), 8.0)
        if st + dur > tl[-1]["t0"] - 0.2: continue   # não invade o cartão final
        ev.append((f"{gdir}/q_{i:02d}.png", st, dur, "q"))
    return sorted(ev, key=lambda e: e[1])

def plan(ids):
    for c in CLIPS:
        if ids and c["id"] not in ids: continue
        tl, total = build_timeline(c)
        cl = [i for i in tl if i["kind"] == "clip"]
        ov = overlays(c, tl)
        print(f"{c['id']} {c['title']!r}: {total:.1f}s, {sum(1 for i in cl if i['cut'])} trechos, "
              f"{sum(1 for i in cl if i['dis_out'])} dissolves, frases: {[round(e[1],1) for e in ov if e[3]=='q']}")

def render_one(c):
    P = PARTS[c["part"]]; segs, _, assets = load(c["part"])
    tl, total = build_timeline(c)
    W = f"{WK}/{c['id']}"; os.makedirs(W, exist_ok=True)
    SRC = P["src"]; vsegs = []
    for k, it in enumerate(tl):
        seg = f"{W}/v{k:03d}.mp4"
        if it["kind"] == "card":
            n = int(round(it["d"] * FPS))
            fade = f"fade=t=in:st=0:d=0.35:color=0x1A1C1B,fade=t=out:st={it['d']-0.35:.3f}:d=0.35:color=0x1A1C1B"
            run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", str(FPS), "-i", f"{S}/work2/gfx/card_bg.png",
                 "-vf", f"format=yuv420p,{fade}", "-frames:v", str(n), "-c:v", "libx264", "-preset", "fast",
                 "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), seg])
            vsegs.append(seg); continue
        n = int(round(it["d"] * FPS)); n_main = n - (DIS if it["dis_out"] else 0)
        vf = make_vf(P, it)
        if it["fo"]: vf += f",fade=t=out:st={it['d']-it['fo']:.4f}:d={it['fo']}:color=0x1A1C1B"
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{it['i']:.4f}", "-i", SRC, "-an", "-vf", vf, "-frames:v", str(n_main),
             "-c:v", "libx264", "-preset", "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), seg])
        vsegs.append(seg)
        if it["dis_out"]:
            B = tl[k + 1]; tseg = f"{W}/t{k:03d}.mp4"
            fg = (f"[0:v]{make_vf(P, it, toff=it['d'] - DIS / FPS)},setpts=PTS-STARTPTS[a];"
                  f"[1:v]{make_vf(P, B)},setpts=PTS-STARTPTS[b];[a][b]blend=all_expr='A*(1-T*5)+B*(T*5)'[o]")
            run(["ffmpeg", "-v", "error", "-y", "-ss", f"{it['o'] - DIS / FPS:.4f}", "-i", SRC, "-ss", f"{B['i']:.4f}",
                 "-i", SRC, "-filter_complex", fg, "-map", "[o]", "-frames:v", str(DIS), "-c:v", "libx264", "-preset",
                 "fast", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), tseg])
            vsegs.append(tseg)
    open(f"{W}/vlist.txt", "w").write("".join(f"file '{s}'\n" for s in vsegs))

    # áudio à parte
    pieces, cur = [], None
    for it in tl:
        if it["kind"] == "card":
            if cur: pieces.append(cur); cur = None
            pieces.append(("silence", it["d"]))
        elif cur and not it["cut"] and abs(cur[1] - it["i"]) < 1e-4: cur[1] = it["o"]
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
                      f"afade=t=in:st=0:d=0.03,afade=t=out:st={d-0.08:.4f}:d=0.08[a{k}]")
        labels.append(f"[a{k}]")
    fg.append("".join(labels) + f"concat=n={len(pieces)}:v=0:a=1,highpass=f=70,loudnorm=I=-14:TP=-1.5:LRA=9[out]")
    run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-filter_complex", ";".join(fg), "-map", "[out]", "-ar", "48000",
         "-c:a", "pcm_s16le", f"{W}/audio.wav"])

    # legendas
    words = []
    for s in segs:
        for w in s["words"]:
            txt = fix_word(P, w)
            if not txt: continue
            if w["s"] < c["a"] - 0.02 or w["e"] > c["b"] + 0.4: continue   # palavra de fora do trecho
            mid = (w["s"] + w["e"]) / 2; o = src_to_out(tl, mid)
            if o is None: continue
            words.append((txt, o - (mid - w["s"]), o + (w["e"] - mid)))
    groups, cur = [], []
    for it_ in words:
        if cur and (len(cur) >= 6 or sum(len(x[0]) + 1 for x in cur) > 34 or it_[1] - cur[-1][2] > 0.5
                    or re.search(r"[.?!]$", cur[-1][0])):
            groups.append(cur); cur = []
        cur.append(it_)
    if cur: groups.append(cur)
    cap_ev = []
    for gi, g in enumerate(groups):
        g_end = g[-1][2] + 0.3
        if gi + 1 < len(groups): g_end = min(g_end, groups[gi + 1][0][1])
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
        card = tl[-1]; a, b2 = card["text"]; st, en = card["t0"], card["t0"] + card["d"]
        f.write(f"Dialogue: 1,{ts_ass(st)},{ts_ass(en)},CardT,,0,0,0,,{{\\move(960,488,960,470,100,700)\\fad(350,300)}}{a}\n")
        f.write(f"Dialogue: 1,{ts_ass(st)},{ts_ass(en)},CardT,,0,0,0,,{{\\an5\\pos(960,568)\\p1\\bord0\\shad0\\c{COBRE}&\\fscx0\\t(150,800,\\fscx100)\\fad(100,300)}}m -150 0 l 150 0 l 150 6 l -150 6\n")
        f.write(f"Dialogue: 1,{ts_ass(st)},{ts_ass(en)},CardS,,0,0,0,,{{\\pos(960,650)\\fad(600,300)}}{b2}\n")

    evs = overlays(c, tl)
    os.makedirs(f"{OUTROOT}/parte{c['part']}", exist_ok=True)
    out = f"{OUTROOT}/parte{c['part']}/{c['id']}_{c['slug']}.mp4"
    cmd = ["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{W}/vlist.txt", "-i", f"{W}/audio.wav"]
    for png, st, dur, kind in evs:
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{dur:.3f}", "-i", png]
    fgv = ["[0:v]format=yuv420p[b0]"]
    for j, (png, st, dur, kind) in enumerate(evs):
        idx = j + 2
        if kind == "hl":   # já visível no 1º quadro (capa); só some no fim
            fgv.append(f"[{idx}:v]format=rgba,fade=t=out:st={dur-0.5:.3f}:d=0.5:alpha=1,setpts=PTS+{st:.3f}/TB[o{j}]")
            xe = "0"
        else:
            fgv.append(f"[{idx}:v]format=rgba,fade=t=in:st=0:d=0.55:alpha=1,fade=t=out:st={dur-0.55:.3f}:d=0.55:alpha=1,"
                       f"setpts=PTS+{st:.3f}/TB[o{j}]")
            xe = f"-34*pow(1-min(max((t-{st:.3f})/0.9,0),1),3)"
        fgv.append(f"[b{j}][o{j}]overlay=x='{xe}':y=0:eof_action=pass:format=yuv420[b{j+1}]")
    fgv.append(f"[b{len(evs)}]ass={ass}:fontsdir={FONTS}[vout]")
    cmd += ["-filter_complex", ";".join(fgv), "-map", "[vout]", "-map", "1:a", "-c:v", "libx264", "-preset", "medium",
            "-crf", "21", "-maxrate", "9M", "-bufsize", "18M", "-pix_fmt", "yuv420p", "-profile:v", "high",
            "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", out]
    run(cmd)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of",
                                         "csv=p=0", out]).strip())
    # capítulo de origem + trecho da legenda para o texto de publicação
    meta = dict(id=c["id"], part=c["part"], file=os.path.relpath(out, OUTROOT), dur=round(dur, 1), title=c["title"],
                src_start=c["a"], src_end=c["b"], quotes=[os.path.basename(e[0]) for e in evs if e[3] == "q"],
                text=" ".join(" ".join(x[0] for x in g) for g in groups))
    json.dump(meta, open(f"{WK}/meta_{c['id']}.json", "w"), ensure_ascii=False)
    print(f"{out}: {dur:.1f}s")

if __name__ == "__main__":
    mode, ids = sys.argv[1], sys.argv[2:]
    if mode == "plan": plan(ids)
    else:
        for c in CLIPS:
            if not ids or c["id"] in ids: render_one(c)
