# EXEMPLE (sketch « Un site comme Amazon ») : visio à deux fenêtres, personnages à poses détourées,
# bouche pilotée par le volume, rebonds, gros plans, bloc-notes qui s'allonge, chute. Copier dans <projet>/sources/gen.py et adapter.
# Génère index.html du sketch « Un site comme Amazon » (visio, personnages qui parlent et bougent).
# Entrées : voix/timing.json, voix/dialogue.wav, sources/mouths.json, assets/chars/*.png
import json, html, wave, array, struct, math, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
W, H = 1080, 1920
T = json.load(open("voix/timing.json"))
MOUTH = json.load(open("sources/mouths.json"))
SKIN = {"T": "#af7758", "S": "#fac2a9"}
FILE = {"T": "theo", "S": "sandrine"}
NAMES = {"T": "Théo", "S": "Sandrine"}
COLORS = {"T": "#ffb35c", "S": "#ff8fc8"}

def L(n): return T[n - 1]
def wt(n, sub):
    for w in L(n)["voices"][0]["words"]:
        if sub.lower() in w["w"].lower(): return w["s"]
    raise KeyError((n, sub))
def png_size(p):
    with open(p, "rb") as f: d = f.read(24)
    return struct.unpack(">II", d[16:24])

T_END = L(30)["end"] + 0.35          # chute visuelle
TOTAL = round(T_END + 5.2, 2)

out, js = [], []
def J(s): js.append(s)

# ---------- personnages ----------
SCALE = {"T": 1.0, "S": 0.95}
def rig(rid, who, s, ax, ay, z=5):
    """Personnage : rig (position, rebond, inclinaison) > pop (échelle) > breath (respiration) > poses."""
    poses = []
    for n in range(1, 7):
        name = f"{FILE[who]}{n}"; pw, ph = png_size(f"assets/chars/{name}.png")
        mx, my, mw, pp = MOUTH[name]; w, h = pw * s, ph * s
        mxp, myp = mx / 100 * w, my / 100 * h
        mwp = mw / 100 * pw * s; ppp = pp / 100 * pw * s
        poses.append(f'''<div class="pose pose-{who} pose-{who}-{n}" style="left:{-mxp:.1f}px;top:{-h:.1f}px;width:{w:.1f}px;height:{h:.1f}px">
              <img src="assets/chars/{name}.png" alt="" style="width:100%;height:100%" />
              <div class="mouth" style="left:{mxp:.1f}px;top:{myp:.1f}px">
                <div class="patch" style="width:{ppp:.1f}px;height:{mwp * 0.8:.1f}px;margin-left:{-ppp / 2:.1f}px;margin-top:{-mwp * 0.4:.1f}px;background:radial-gradient(closest-side,{SKIN[who]} 72%,rgba(0,0,0,0) 100%)"></div>
                <div class="open o-{who}" style="width:{mwp:.1f}px;height:{mwp * 0.62:.1f}px;margin-left:{-mwp / 2:.1f}px;margin-top:{-mwp * 0.31:.1f}px"></div>
              </div>
            </div>''')
    return f'''<div id="{rid}" class="rig rig-{who}" style="left:{ax}px;top:{ay}px;z-index:{z}"><div class="pop pop-{who}"><div class="breath breath-{who}">
            {"".join(poses)}
          </div></div></div>'''

# ---------- interface visio ----------
WS = dict(x=40, y=150, w=1000, h=760)
WT = dict(x=40, y=950, w=1000, h=760)
S_AX, S_AY = 500, WS["h"] + 30
T_AX, T_AY = 320, WT["h"] + 30
S_MOUTH_Y = S_AY - (1 - 0.443) * 773 * SCALE["S"]
T_MOUTH_Y = T_AY - (1 - 0.387) * 733 * SCALE["T"]

NOTES = [  # (id, texte, temps d'apparition)
    ("n1", "Site « simple »", wt(3, "simple")),
    ("n2", "« comme Amazon »", wt(6, "Amazon")),
    ("n3", "Paiement", wt(7, "paiement")),
    ("n4", "Suivi des colis", wt(7, "colis")),
    ("n5", "Avis clients", wt(7, "clients")),
    ("n6", "Recommandations", wt(9, "recommandations")),
    ("n7", "Livraison en 1 jour", wt(11, "jour")),
    ("n8", "Drones (!!)", wt(15, "drones")),
    ("n9", "Stocker les cartes", wt(17, "cartes")),
    ("n10", "Appli sans internet ?!", wt(21, "internet")),
    ("n11", "Budget : 500 €", wt(25, "euros")),
]
notes_html = "".join(f'<div id="{i}" class="note"><span class="box"></span><span class="nt">{html.escape(t)}</span>{"<span id=n9-strike class=strike data-layout-ignore></span>" if i == "n9" else ""}{"<span id=n11-ring class=ring></span>" if i == "n11" else ""}</div>' + ('<div id="n9b" class="note sub" data-layout-ignore>→ prestataire (PCI DSS)</div>' if i == "n9" else "") for i, t, _ in NOTES)

DRONE = '''<svg viewBox="0 0 220 120" width="220" height="120"><g stroke="#1b1b1b" stroke-width="5" fill="#9aa4b2">
  <rect x="70" y="40" width="80" height="26" rx="10"/><line x1="70" y1="50" x2="30" y2="30"/><line x1="150" y1="50" x2="190" y2="30"/>
  <ellipse cx="30" cy="24" rx="28" ry="6" fill="#d9dee5"/><ellipse cx="190" cy="24" rx="28" ry="6" fill="#d9dee5"/>
  <line x1="110" y1="66" x2="110" y2="80"/><rect x="88" y="80" width="44" height="34" rx="4" fill="#f2b7d0"/>
  <path d="M104 80 q6 -10 12 0" fill="none"/></g></svg>'''

out.append(f'''      <div id="ui" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="0" style="z-index:1">
        <div id="topbar"><span id="rec"></span><span id="title">Appel vidéo · Projet site web</span></div>
        <div id="ws" class="win" style="left:{WS["x"]}px;top:{WS["y"]}px;width:{WS["w"]}px;height:{WS["h"]}px">
          <div id="ws-cam" class="cam" style="transform-origin:{S_AX}px {S_MOUTH_Y:.0f}px">
            <img class="decor" src="assets/img/decor_sandrine.jpg" alt="" />
            {rig("rig-s", "S", SCALE["S"], S_AX, S_AY)}
          </div>
          <div id="drone" class="drone">{DRONE}</div>
          <div class="tag">Sandrine · Bougies &amp; Co</div>
        </div>
        <div id="wt" class="win" style="left:{WT["x"]}px;top:{WT["y"]}px;width:{WT["w"]}px;height:{WT["h"]}px">
          <div id="wt-cam" class="cam" style="transform-origin:{T_AX}px {T_MOUTH_Y:.0f}px">
            <img class="decor" src="assets/img/decor_theo.jpg" alt="" />
            {rig("rig-t", "T", SCALE["T"], T_AX, T_AY)}
          </div>
          <div id="notes" data-layout-allow-overlap><div id="notes-h">Notes · appel Sandrine</div>{notes_html}</div>
          <div class="tag" data-layout-allow-overlap>Théo · dev freelance</div>
        </div>
        <div id="ctrl"><span class="b"><svg viewBox="0 0 24 24" width="44" height="44"><path d="M12 3a3 3 0 0 0-3 3v6a3 3 0 0 0 6 0V6a3 3 0 0 0-3-3zM6 11a6 6 0 0 0 12 0M12 17v4" stroke="#fff" stroke-width="2" fill="none" stroke-linecap="round"/></svg></span><span class="b"><svg viewBox="0 0 24 24" width="44" height="44"><rect x="3" y="7" width="12" height="10" rx="2" stroke="#fff" stroke-width="2" fill="none"/><path d="M15 11l6-3v8l-6-3z" stroke="#fff" stroke-width="2" fill="none" stroke-linejoin="round"/></svg></span><span class="b red"><svg viewBox="0 0 24 24" width="48" height="48"><path d="M3 14c5-4 13-4 18 0l-2 3-4-1v-3c-2-.6-4-.6-6 0v3l-4 1z" fill="#fff"/></svg></span></div>
      </div>''')

# ---------- gros plans de Théo (plein écran) ----------
CU = [(14, 1.06), (22, 1.08), (26, 1.16)]
CU_AX, CU_AY, CU_S = 540, 1960, 2.5
for n, push in CU:
    a = L(n)["start"] - 0.06; b = min(L(n + 1)["start"] - 0.06, L(n)["end"] + 0.45)
    out.append(f'''      <div id="cu{n}" class="clip cu" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="1" style="z-index:20">
        <div id="cu{n}-cam" class="cam" style="transform-origin:540px 760px">
          <img class="decor-full" src="assets/img/decor_theo.jpg" alt="" />
          {rig(f"rig-cu{n}", "T", CU_S, CU_AX, CU_AY)}
        </div>
        <div class="tag big">Théo · dev freelance</div>
      </div>''')
    J(f'tl.fromTo("#cu{n}-cam", {{scale: 1}}, {{scale: {push}, duration: {b - a:.3f}, ease: "power1.out"}}, {a:.3f});')

# ---------- poses ----------
P = [(0, "S", 1), (0, "T", 1), (L(4)["start"], "T", 4), (wt(5, "Amazon"), "S", 6), (L(5)["end"] + 0.15, "T", 5),
     (L(7)["start"], "S", 2), (L(10)["start"], "T", 2), (L(11)["start"], "S", 3), (L(13)["start"], "S", 1),
     (L(14)["start"] - 0.06, "T", 5), (L(15)["start"], "S", 4), (L(16)["start"], "T", 3), (L(17)["start"], "S", 1),
     (wt(17, "cartes"), "S", 4), (L(18)["start"], "T", 4), (L(19)["start"], "S", 5), (L(20)["start"], "T", 5),
     (L(21)["start"], "S", 2), (L(21)["end"] + 0.1, "S", 1), (L(22)["start"] - 0.06, "T", 6), (L(23)["start"], "S", 6),
     (L(24)["start"], "T", 1), (L(25)["start"], "S", 1), (L(26)["start"] - 0.06, "T", 5), (L(27)["start"], "S", 3),
     (wt(27, "neveu"), "S", 4), (L(28)["start"], "T", 4), (L(29)["start"], "S", 6), (wt(29, "panier"), "S", 5),
     (L(30)["start"], "T", 1)]
for t, who, n in P:
    J(f'tl.set(".pose-{who}", {{opacity: 0}}, {t:.3f}); tl.set(".pose-{who}-{n}", {{opacity: 1}}, {t:.3f});')
    if t > 0: J(f'tl.fromTo(".pop-{who}", {{scale: 0.95}}, {{scale: 1, duration: 0.2, ease: "back.out(3)"}}, {t:.3f});')

# respiration (les deux, tout le temps)
for who, per in (("S", 1.7), ("T", 2.1)):
    J(f'tl.fromTo(".breath-{who}", {{scaleY: 1, scaleX: 1}}, {{scaleY: 1.014, scaleX: 0.996, duration: {per}, ease: "sine.inOut", yoyo: true, repeat: {int(TOTAL / per)}}}, 0);')

# rebonds et inclinaison sur la parole
for l in T:
    who = l["who"]; tilt = 1.6 if l["n"] % 4 in (1, 2) else -1.6
    J(f'tl.to(".rig-{who}", {{rotation: {tilt}, duration: 0.35, ease: "sine.out"}}, {l["start"]:.3f}); tl.to(".rig-{who}", {{rotation: 0, duration: 0.4, ease: "sine.inOut"}}, {l["end"]:.3f});')
    last = -9
    for w in l["voices"][0]["words"]:
        clean = "".join(c for c in w["w"] if c.isalpha())
        if (len(clean) >= 5 or "!" in w["w"]) and w["s"] - last > 0.3:
            amp = 14 if "!" in w["w"] else 9
            J(f'tl.to(".rig-{who}", {{y: -{amp}, duration: 0.1, ease: "power2.out"}}, {w["s"]:.3f}); tl.to(".rig-{who}", {{y: 0, duration: 0.17, ease: "power2.in"}}, {w["s"] + 0.1:.3f});')
            last = w["s"]
    # locuteur actif : contour vert
    win = "#ws" if who == "S" else "#wt"
    J(f'tl.to("{win}", {{borderColor: "#3ddc84", duration: 0.12}}, {l["start"]:.3f}); tl.to("{win}", {{borderColor: "#2a2e38", duration: 0.25}}, {l["end"] + 0.05:.3f});')

# ---------- bouche pilotée par le volume de la voix ----------
wf = wave.open("voix/dialogue.wav"); SR = wf.getframerate(); X = array.array("h", wf.readframes(wf.getnframes()))
FPS = 20
def rms(t):
    i = int(t * SR); seg = X[i:i + SR // FPS:2]
    return math.sqrt(sum(v * v for v in seg) / len(seg)) if seg else 0
for who in ("S", "T"):
    lines = [l for l in T if l["who"] == who]
    vals = []
    for l in lines:
        f0, f1 = int(l["start"] * FPS), int(l["end"] * FPS) + 1
        vals += [(f / FPS, rms(f / FPS)) for f in range(f0, f1)]
    peak = sorted(v for _, v in vals)[int(len(vals) * 0.92)]
    J(f'tl.set(".o-{who}", {{scaleY: 0.14}}, 0);')
    prev = 0.14
    for l in lines:
        f0, f1 = int(l["start"] * FPS), int(l["end"] * FPS) + 1
        for f in range(f0, f1):
            v = min(1, max(0, (rms(f / FPS) - peak * 0.08) / (peak * 0.85)))
            o = round(0.14 + 0.86 * math.sqrt(v), 1)
            if abs(o - prev) >= 0.1:
                J(f'tl.to(".o-{who}", {{scaleY: {o}, duration: {1 / FPS:.3f}, ease: "none"}}, {f / FPS:.3f});'); prev = o
        if prev != 0.14:
            J(f'tl.to(".o-{who}", {{scaleY: 0.14, duration: 0.08, ease: "none"}}, {l["end"] + 0.02:.3f});'); prev = 0.14

# ---------- mise en scène ----------
J(f'tl.fromTo(".win", {{scale: 0.92, opacity: 0}}, {{scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.8)", stagger: 0.12}}, 0);')
# Sandrine collée à la caméra, puis recule sur « vois »
J(f'tl.set("#ws-cam", {{scale: 2.3, y: 120}}, 0); tl.to("#ws-cam", {{x: 30, duration: 0.6, ease: "sine.inOut", yoyo: true, repeat: 2}}, 0.3);')
J(f'tl.to("#ws-cam", {{scale: 1, y: 0, x: 0, duration: 0.55, ease: "back.out(1.5)"}}, {wt(1, "vois") - 0.05:.3f});')
# silence après « comme Amazon » : zoom lent sur Théo figé
for n in (5, 21):
    a, b = L(n)["end"] + 0.05, L(n + 1)["start"]
    J(f'tl.fromTo("#wt-cam", {{scale: 1}}, {{scale: 1.4, duration: {b - a:.3f}, ease: "power1.inOut"}}, {a:.3f}); tl.to("#wt-cam", {{scale: 1, duration: 0.3, ease: "power2.out"}}, {L(n + 2)["start"] - 0.1 if n == 21 else b + 0.05:.3f});')
# notes qui s'allongent
for i, _, t in NOTES:
    J(f'tl.fromTo("#{i}", {{opacity: 0, x: -24}}, {{opacity: 1, x: 0, duration: 0.22, ease: "back.out(2)"}}, {t:.3f});')
t_non = wt(18, "non")
J(f'tl.fromTo("#n9-strike", {{scaleX: 0}}, {{scaleX: 1, duration: 0.25, ease: "power2.out"}}, {t_non:.3f}); tl.to("#n9 .nt", {{color: "#c0392b", duration: 0.2}}, {t_non:.3f});')
J(f'tl.fromTo("#n9b", {{opacity: 0, x: -24}}, {{opacity: 1, x: 0, duration: 0.25, ease: "back.out(2)"}}, {wt(18, "prestataire"):.3f});')
J(f'tl.fromTo("#n11-ring", {{opacity: 0, scale: 1.6}}, {{opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)"}}, {L(27)["start"]:.3f});')
# drone
td = wt(15, "drones")
J(f'tl.fromTo("#drone", {{x: -260, y: 140}}, {{x: 1060, y: 60, duration: 2.4, ease: "none"}}, {td:.3f}); tl.fromTo("#drone svg", {{y: 0}}, {{y: -18, duration: 0.2, yoyo: true, repeat: 11, ease: "sine.inOut"}}, {td:.3f});')

# ---------- chute : le bouton « Ajouter au panier » ----------
out.append(f'''      <div id="end" data-layout-allow-overlap class="clip" data-start="{T_END:.3f}" data-duration="{TOTAL - T_END:.3f}" data-track-index="2" style="z-index:40">
        <div id="end-dim" data-layout-ignore></div>
        <div id="btn"><svg viewBox="0 0 24 24" width="72" height="72"><path d="M3 4h3l2.4 10.2a2 2 0 0 0 2 1.6h7.2a2 2 0 0 0 2-1.5L21 8H7" stroke="#1b1b1b" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10" cy="20" r="1.6" fill="#1b1b1b"/><circle cx="18" cy="20" r="1.6" fill="#1b1b1b"/></svg><span>Ajouter au panier</span></div>
        <div id="cursor"><svg viewBox="0 0 24 24" width="84" height="84"><path d="M4 2l16 11-7 1.5L9.5 21z" fill="#fff" stroke="#1b1b1b" stroke-width="1.8" stroke-linejoin="round"/></svg></div>
        <div id="cart" data-layout-ignore><div id="cart-h">Votre panier</div><div id="cart-0">0 article</div><div id="cart-p">Panier disponible en phase 2.</div></div>
      </div>''')
J(f'tl.fromTo("#end-dim", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {T_END:.3f});')
J(f'tl.fromTo("#btn", {{y: -1300, rotation: -8}}, {{y: 0, rotation: 0, duration: 0.55, ease: "bounce.out"}}, {T_END + 0.1:.3f});')
t_click = T_END + 1.7
J(f'tl.fromTo("#cursor", {{x: 380, y: 700, opacity: 0}}, {{x: 0, y: 0, opacity: 1, duration: 0.8, ease: "power2.inOut"}}, {T_END + 0.8:.3f});')
J(f'tl.to("#btn", {{scale: 0.92, duration: 0.08}}, {t_click:.3f}); tl.to("#btn", {{scale: 1, duration: 0.2, ease: "back.out(3)"}}, {t_click + 0.08:.3f}); tl.to("#cursor", {{scale: 0.85, duration: 0.08, yoyo: true, repeat: 1}}, {t_click:.3f});')
J(f'tl.fromTo("#cart", {{opacity: 0, y: 60, scale: 0.9}}, {{opacity: 1, y: 0, scale: 1, duration: 0.4, ease: "back.out(2)"}}, {t_click + 0.25:.3f});')
J(f'tl.fromTo("#cart-p", {{opacity: 0}}, {{opacity: 1, duration: 0.3}}, {t_click + 1.2:.3f});')

# ---------- sous-titres (morceaux de 6 mots max, coupés sur la ponctuation) ----------
cu_lines = {n for n, _ in CU}
for l in T:
    n = l["n"]; who = l["who"]; words = l["voices"][0]["words"]
    chunks, cur = [], []
    for k, w in enumerate(words):
        cur.append(k)
        if len(cur) >= 6 or (w["w"][-1] in ".?!…" and len(cur) >= 2 and k < len(words) - 1 and len(words) - 1 - k >= 2):
            chunks.append(cur); cur = []
    if cur:
        if chunks and len(cur) <= 2 and len(chunks[-1]) + len(cur) <= 7: chunks[-1] += cur
        else: chunks.append(cur)
    line_end = min((T[n]["start"] - 0.05) if n < len(T) else l["end"] + 1.0, l["end"] + 0.6)
    for c, ks in enumerate(chunks):
        a = (l["start"] - 0.05) if c == 0 else words[ks[0]]["s"] - 0.05
        b = (words[chunks[c + 1][0]]["s"] - 0.05) if c + 1 < len(chunks) else line_end
        spans = []
        for k in ks:
            w = words[k]
            spans.append(f'<span id="w{n}-{k}" class="w">{html.escape(w["w"])}</span>')
            J(f'tl.fromTo("#w{n}-{k}", {{opacity: 0.3}}, {{opacity: 1, duration: 0.06, ease: "none"}}, {w["s"]:.3f});')
        pos = "cap-cu" if n in cu_lines else "cap-in"
        cid = f"{n}-{c}"
        out.append(f'''      <div id="cap-{cid}" data-layout-allow-overlap class="clip cap" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="3" style="z-index:50">
        <div id="capin-{cid}" class="{pos}"><div class="who" style="color:{COLORS[who]}">{NAMES[who]}</div><div class="line">{" ".join(spans)}</div></div>
      </div>''')
        if c == 0: J(f'tl.fromTo("#capin-{cid}", {{scale: 0.9, y: 10}}, {{scale: 1, y: 0, duration: 0.15, ease: "back.out(2)"}}, {a:.3f});')

# ---------- sons ----------
pops = [t for _, _, t in NOTES]
A = [("dialogue", "dialogue.mp3", 0.0, None, 1.0, {}),
     ("music-a", "musique.mp3", 0.3, L(5)["end"] + 0.05 - 0.3, 0.13, {"data-fade-in": "0.5"}),
     ("music-b", "musique.mp3", L(6)["start"], L(26)["start"] - L(6)["start"], 0.13, {"data-media-start": f'{L(6)["start"] - 0.3:.3f}'}),
     ("music-c", "musique.mp3", L(27)["start"], TOTAL - L(27)["start"], 0.13, {"data-media-start": f'{L(27)["start"] - 0.3:.3f}', "data-fade-out": "1.2"}),
     ("sfx-join", "join.mp3", 0.0, 1.5, 0.6, {}),
     ("sfx-scratch", "scratch.mp3", L(5)["end"] + 0.02, 0.8, 0.7, {}),
     ("sfx-cricket", "cricket.mp3", L(5)["end"] + 0.1, 1.3, 0.8, {"data-fade-out": "0.3"}),
     ("sfx-cricket2", "cricket.mp3", L(21)["end"] - 0.35, 1.3, 0.7, {"data-fade-out": "0.3"}),
     ("sfx-drone", "drone.mp3", td, 2.5, 0.5, {}),
     ("sfx-buzzer", "buzzer.mp3", t_non, 0.8, 0.45, {}),
     ("sfx-sting", "sting.mp3", L(26)["start"] - 0.05, 2.0, 0.55, {}),
     ("sfx-button", "button.mp3", T_END + 0.1, 1.5, 0.8, {}),
     ("sfx-wah", "wahwah.mp3", t_click - 0.05, 3.0, 0.6, {})]
A += [(f"sfx-pop{k}", "pop.mp3", t, 0.5, 0.35, {}) for k, t in enumerate(pops)]
for aid, f, st, du, vol, ex in A:
    dur = f' data-duration="{du:.3f}"' if du else ""
    extra = "".join(f' {k}="{v}"' for k, v in ex.items())
    lane = 4 if aid == "dialogue" else (5 if aid.startswith("music") else 6)
    out.append(f'      <audio id="{aid}" class="clip" src="assets/audio/{f}" data-start="{st:.3f}"{dur} data-track-index="{lane}" data-volume="{vol}"{extra}></audio>')

CSS = f'''
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; background: #14161c; font-family: "Archivo Black", sans-serif; }}
      #ui {{ position: absolute; inset: 0; }}
      #topbar {{ position: absolute; top: 60px; left: 0; right: 0; text-align: center; font-family: Nunito, sans-serif; font-weight: 800; font-size: 32px; color: #c9ced8; }}
      #rec {{ display: inline-block; width: 18px; height: 18px; border-radius: 50%; background: #ff4d4d; margin-right: 14px; vertical-align: 2px; }}
      .win {{ position: absolute; overflow: hidden; border-radius: 30px; border: 6px solid #2a2e38; background: #222; }}
      .cam {{ position: absolute; inset: 0; }}
      .decor {{ position: absolute; left: -10px; top: -2px; width: 1020px; height: 762px; }}
      .decor-full {{ position: absolute; left: -746px; top: 0; width: 2572px; height: 1920px; }}
      .rig {{ position: absolute; width: 0; height: 0; }}
      .pop, .breath {{ position: absolute; left: 0; top: 0; width: 0; height: 0; }}
      .pose {{ position: absolute; opacity: 0; }}
      .pose img {{ display: block; }}
      .mouth {{ position: absolute; width: 0; height: 0; }}
      .patch, .open {{ position: absolute; left: 0; top: 0; }}
      .open {{ border-radius: 50%; background: #5a1a22; border: 3px solid #141414; box-sizing: border-box; overflow: hidden; }}
      .open::after {{ content: ""; position: absolute; left: 22%; right: 22%; bottom: -12%; height: 45%; border-radius: 50%; background: #e0707e; }}
      .tag {{ position: absolute; left: 22px; top: 20px; padding: 8px 18px; border-radius: 14px; background: rgba(10,12,16,.62); color: #fff; font-family: Nunito, sans-serif; font-weight: 800; font-size: 28px; }}
      .tag.big {{ left: 60px; top: 150px; font-size: 32px; }}
      .drone {{ position: absolute; left: 0; top: 0; z-index: 8; }}
      #notes {{ position: absolute; left: 600px; top: 86px; width: 372px; height: 648px; padding: 20px 22px; box-sizing: border-box; background: #fff4bf; border-radius: 12px; box-shadow: 0 10px 0 rgba(0,0,0,.25); transform: rotate(1.5deg); z-index: 9; font-family: Nunito, sans-serif; color: #1b1b1b; }}
      #notes-h {{ font-weight: 900; font-size: 26px; border-bottom: 3px solid #1b1b1b; padding-bottom: 8px; margin-bottom: 10px; }}
      .note {{ position: relative; font-weight: 800; font-size: 28px; line-height: 1.05; margin: 8px 0; opacity: 0; }}
      .note.sub {{ font-size: 24px; color: #c0392b; margin-top: -4px; padding-left: 34px; }}
      .box {{ display: inline-block; width: 20px; height: 20px; border: 3px solid #1b1b1b; border-radius: 4px; margin-right: 10px; vertical-align: -3px; }}
      .strike {{ position: absolute; left: 30px; right: 0; top: 50%; height: 5px; background: #e23b2e; transform-origin: 0 50%; }}
      .ring {{ position: absolute; left: 22px; top: -8px; width: 230px; height: 44px; border: 4px solid #e23b2e; border-radius: 50%; }}
      .cu {{ position: absolute; inset: 0; overflow: hidden; background: #222; }}
      #ctrl {{ position: absolute; left: 0; right: 0; top: 1748px; text-align: center; z-index: 30; }}
      #ctrl .b {{ display: inline-flex; align-items: center; justify-content: center; width: 96px; height: 96px; border-radius: 50%; background: #2f343f; margin: 0 22px; }}
      #ctrl .b.red {{ background: #e5484d; width: 124px; border-radius: 48px; }}
      .cap-in, .cap-cu {{ position: absolute; left: 110px; right: 110px; text-align: center; }}
      .cap-in {{ top: 840px; }}
      .cap-cu {{ top: 1270px; }}
      .who {{ font-family: Nunito, sans-serif; font-weight: 900; font-size: 34px; letter-spacing: 1px; text-transform: uppercase; -webkit-text-stroke: 8px #111; paint-order: stroke fill; }}
      .line {{ font-size: 58px; line-height: 1.15; color: #fff; -webkit-text-stroke: 14px #111; paint-order: stroke fill; }}
      #end-dim {{ position: absolute; inset: 0; background: rgba(8,9,12,.72); }}
      #btn {{ position: absolute; left: 140px; width: 800px; top: 640px; height: 170px; border-radius: 85px; background: #ffb020; border: 7px solid #1b1b1b; box-shadow: 0 14px 0 #1b1b1b; display: flex; align-items: center; justify-content: center; gap: 22px; font-size: 56px; color: #1b1b1b; }}
      #cursor {{ position: absolute; left: 640px; top: 760px; }}
      #cart {{ position: absolute; left: 190px; width: 700px; top: 960px; padding: 34px; box-sizing: border-box; background: #fff; border-radius: 26px; border: 6px solid #1b1b1b; text-align: center; font-family: Nunito, sans-serif; color: #1b1b1b; }}
      #cart-h {{ font-weight: 900; font-size: 44px; }}
      #cart-0 {{ font-family: "Archivo Black", sans-serif; font-size: 72px; margin: 10px 0; }}
      #cart-p {{ font-weight: 800; font-size: 36px; color: #c0392b; }}
'''
doc = f'''<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>{CSS}    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
{chr(10).join(out)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      {(chr(10) + "      ").join(js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open("index.html", "w").write(doc)
print("ok total", TOTAL, "tweens", len(js))
