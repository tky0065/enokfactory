# EXEMPLE (sketch « Tout est vert », panne Amazon S3) : copier dans <projet>/sources/gen.py, puis adapter
# SHOTS (plans), les cartes (repère, gag, carton final), COLORS/NAMES (personnages) et AUDIO (sons).
# Lancer depuis la racine du projet : python3 sources/gen.py && npx hyperframes check
import json, html

T = json.load(open("voix/timing.json"))
W, H = 1080, 1920
IW, IH = 1080, 1935           # image 1536x2752 ramenée à 1080 de large
FOCUS_Y = 560                 # où atterrit le point visé à l'écran (au-dessus des sous-titres)
END = 44.9                    # début du carton final
TOTAL = 51.0

def word_t(line, word):
    for v in T[line - 1]["voices"]:
        for w in v["words"]:
            if w["w"].lower().startswith(word.lower()):
                return w["s"]
    raise KeyError((line, word))

def cam(fx, fy, s):
    """Translation pour que le point (fx, fy) de l'image arrive en (540, FOCUS_Y) à l'échelle s."""
    tx = W / 2 - s * fx * IW
    ty = FOCUS_Y - s * fy * IH
    tx = min(0, max(W - s * IW, tx))
    ty = min(0, max(H - s * IH, ty))
    return {"x": round(tx, 1), "y": round(ty, 1), "scale": s}

T_ENTREE = word_t(3, "Entrée")
T_S3 = word_t(13, "S3")
T_CHAOS = 16.0

# plans : (id, image, début, fin, caméra départ, caméra arrivée, ease)
SHOTS = [
    ("bureau",    "s1", 0.0,   T_ENTREE, cam(.5, .5, 1.0),  cam(.62, .70, 1.18), "sine.inOut"),
    ("entree",    "s1", T_ENTREE, 9.45,  cam(.70, .80, 1.9), cam(.70, .80, 2.05), "power2.out"),
    ("gorgee",    "s2", 9.45,  13.55,    cam(.45, .30, 1.04), cam(.42, .27, 1.16), "sine.inOut"),
    ("unpeuplus", "s1", 13.55, T_CHAOS,  cam(.30, .57, 2.1), cam(.30, .57, 2.25), "sine.inOut"),
    ("chaos",     "s3", T_CHAOS, 19.62,  cam(.50, .30, 1.0), cam(.50, .25, 1.22), "power2.out"),
    ("techn",     "s3", 19.62, 23.28,    cam(.30, .74, 2.1), cam(.30, .74, 2.3), "sine.inOut"),
    ("statut",    "s4", 23.28, 25.38,    cam(.50, .32, 1.0), cam(.50, .30, 1.1), "power1.out"),
    ("vert1",     "s5", 25.38, 26.78,    cam(.50, .76, 1.7), cam(.50, .55, 1.0), "power2.inOut"),
    ("vert2",     "s5", 26.78, 28.30,    cam(.52, .23, 2.3), cam(.52, .23, 2.5), "sine.inOut"),
    ("vert3",     "s5", 28.30, 29.72,    cam(.80, .40, 2.1), cam(.80, .40, 2.25), "sine.inOut"),
    ("rouge",     "s4", 29.72, 31.78,    cam(.50, .30, 1.25), cam(.50, .30, 1.12), "back.out(2)"),
    ("icones",    "s5", 31.78, 35.70,    cam(.34, .53, 1.9), cam(.34, .53, 2.1), "sine.inOut"),
    ("ets3",      "s5", 35.70, 37.88,    cam(.52, .23, 2.2), cam(.52, .23, 2.7), "power1.in"),
    ("panne",     "s5", 37.88, 39.70,    cam(.55, .50, 1.25), cam(.55, .50, 1.3), "sine.inOut"),
    ("clients",   "s6", 39.70, 41.92,    cam(.20, .52, 2.0), cam(.20, .52, 2.15), "sine.inOut"),
    ("tweete",    "s6", 41.92, END,      cam(.50, .45, 1.0), cam(.52, .30, 1.22), "power2.out"),
]

COLORS = {"S": "#b9c3cf", "L": "#7fd36b", "N": "#ff8a80"}
NAMES = {"S": "Sam", "L": "Léa", "N": "Nadia", "S+L": "Sam et Léa"}

out = []
js = []
z = 1
for i, (sid, img, a, b, c0, c1, ease) in enumerate(SHOTS):
    out.append(f'''      <div id="shot-{sid}" class="clip shot" data-layout-allow-overflow data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="1" style="z-index:{z}">
        <img id="img-{sid}" src="assets/img/{img}.jpg" alt="" />
      </div>''')
    js.append(f'tl.fromTo("#img-{sid}", {json.dumps(c0)}, {{...{json.dumps(c1)}, duration: {b - a:.3f}, ease: "{ease}"}}, {a:.3f});')

# tremblement du chaos (déterministe)
shake = [(T_CHAOS + k * 0.05, (-1) ** k * (14 - k)) for k in range(14)]
for t, dx in shake:
    js.append(f'tl.to("#shot-chaos", {{x: {dx}, duration: 0.05, ease: "none"}}, {t:.3f});')
js.append(f'tl.to("#shot-chaos", {{x: 0, duration: 0.05}}, {T_CHAOS + 0.7:.3f});')
# coup de zoom sur « mettez-la en rouge »
t_rouge = word_t(12, "rouge")
js.append(f'tl.fromTo("#shot-rouge", {{scale: 1}}, {{scale: 1.06, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out"}}, {t_rouge:.3f});')

# flash rouge au moment de la panne
out.append(f'''      <div id="flash" class="clip" data-start="{T_CHAOS:.3f}" data-duration="0.6" data-track-index="2" style="z-index:40"></div>''')
js.append(f'tl.fromTo("#flash", {{opacity: 0.85}}, {{opacity: 0, duration: 0.55, ease: "power2.out"}}, {T_CHAOS:.3f});')

# repère temporel d'ouverture
out.append('''      <div id="stamp" class="clip" data-start="0" data-duration="4.2" data-track-index="2" style="z-index:30">
        <div id="stamp-card">
          <div id="stamp-who">Amazon Web Services · 28 février 2017</div>
          <div id="stamp-time">9 h 37</div>
        </div>
      </div>''')
js.append('tl.fromTo("#stamp-card", {y: -40, opacity: 0}, {y: 0, opacity: 1, duration: 0.35, ease: "back.out(1.8)"}, 0.15);')
js.append('tl.to("#stamp-card", {y: -30, opacity: 0, duration: 0.3, ease: "power2.in"}, 3.8);')

# l'icône rouge introuvable
out.append(f'''      <div id="broken" class="clip" data-start="{T_S3 - 0.1:.3f}" data-duration="{36.05 - T_S3 + 0.1:.3f}" data-track-index="2" style="z-index:30">
        <div id="broken-card">
          <svg viewBox="0 0 120 100" width="150" height="125" aria-hidden="true">
            <path d="M8 8h104v84H8z" fill="#fff" stroke="#1b1b1b" stroke-width="6" stroke-dasharray="14 9"/>
            <path d="M20 72l24-26 18 18 14-14 24 22" fill="none" stroke="#c9c9c9" stroke-width="6" stroke-linejoin="round"/>
            <circle cx="84" cy="32" r="10" fill="#e23b2e"/>
            <path d="M58 6L46 40l18 8-14 46" fill="none" stroke="#1b1b1b" stroke-width="6" stroke-linejoin="round"/>
          </svg>
          <div id="broken-name">statut-rouge.png</div>
          <div id="broken-err">stocké sur S3 · introuvable</div>
        </div>
      </div>''')
js.append(f'tl.fromTo("#broken-card", {{scale: 0.6, rotation: -8, opacity: 0}}, {{scale: 1, rotation: -3, opacity: 1, duration: 0.4, ease: "back.out(2.2)"}}, {T_S3 - 0.1:.3f});')

# sous-titres
for l in T:
    who = l["who"]; a = l["start"] - 0.05; b = (T[l["n"]]["start"] - 0.05) if l["n"] < len(T) else l["end"] + 1.5
    b = min(b, l["end"] + 0.6, END)
    words = l["voices"][0]["words"]
    spans = []
    for k, w in enumerate(words):
        spans.append(f'<span id="w{l["n"]}-{k}" class="w">{html.escape(w["w"])}</span>')
        js.append(f'tl.fromTo("#w{l["n"]}-{k}", {{opacity: 0.28}}, {{opacity: 1, duration: 0.06, ease: "none"}}, {w["s"]:.3f});')
    color = COLORS.get(who, "#ffd84a")
    out.append(f'''      <div id="cap-{l["n"]}" class="clip cap" data-start="{a:.3f}" data-duration="{b - a:.3f}" data-track-index="3" style="z-index:50">
        <div id="capin-{l["n"]}" class="cap-in"><div class="who" style="color:{color}">{NAMES[who]}</div><div class="line">{" ".join(spans)}</div></div>
      </div>''')
    js.append(f'tl.fromTo("#capin-{l["n"]}", {{scale: 0.9, y: 12}}, {{scale: 1, y: 0, duration: 0.16, ease: "back.out(2)"}}, {a:.3f});')

# carton final
out.append(f'''      <div id="endcard" class="clip" data-start="{END:.3f}" data-duration="{TOTAL - END:.3f}" data-track-index="1" style="z-index:60">
        <div id="end-check">✓</div>
        <div id="end-1">Histoire vraie.</div>
        <div id="end-2">Amazon S3 · 28 février 2017</div>
        <div id="end-3">Retour à la normale à 13 h 54.</div>
        <div id="end-4">Depuis, la page de statut d'AWS<br/>tourne sur plusieurs régions.</div>
      </div>''')
js.append(f'tl.fromTo("#end-check", {{scale: 0, rotation: -30}}, {{scale: 1, rotation: 0, duration: 0.45, ease: "back.out(2.5)"}}, {END + 0.1:.3f});')
for k, d in enumerate([0.5, 1.2, 1.9, 2.6]):
    js.append(f'tl.fromTo("#end-{k + 1}", {{y: 30, opacity: 0}}, {{y: 0, opacity: 1, duration: 0.3, ease: "power2.out"}}, {END + d:.3f});')

# sons
AUDIO = [
    ("dialogue", "dialogue.mp3", 0.0, None, 1.0, 0, 0),
    ("amb-calme", "calme.mp3", 0.0, T_CHAOS + 0.2, 0.22, 0.4, 0.3),
    ("amb-chaos", "chaos.mp3", T_CHAOS - 0.05, 28.0, 0.16, 0.05, 1.5),
    ("sfx-entree", "entree.mp3", T_ENTREE - 0.045 + 0.033, 1.0, 0.9, 0, 0),
    ("sfx-gorgee", "gorgee.mp3", 9.75, 1.48, 0.8, 0, 0),
    ("sfx-alerte", "alerte.mp3", T_CHAOS - 0.05, 1.05, 0.7, 0, 0.2),
]
for aid, f, st, du, vol, fi, fo in AUDIO:
    extra = ' data-media-start="0.95"' if aid == "sfx-alerte" else ""
    dur = f' data-duration="{du:.3f}"' if du else ""
    fades = (f' data-fade-in="{fi}"' if fi else "") + (f' data-fade-out="{fo}"' if fo else "")
    lane = 4 if aid == "dialogue" else (5 if aid.startswith("amb") else 6)
    out.append(f'      <audio id="{aid}" class="clip" src="assets/audio/{f}" data-start="{st:.3f}"{dur} data-track-index="{lane}" data-volume="{vol}"{fades}{extra}></audio>')

doc = f'''<!doctype html>
<html lang="fr">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      :root {{ --ink: #1b1b1b; --paper: #fff8ec; --green: #1f9d55; --red: #e23b2e; }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: #f4e7d3; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; font-family: "Archivo Black", sans-serif; }}
      .shot {{ position: absolute; inset: 0; overflow: hidden; background: #f4e7d3; }}
      .shot img {{ position: absolute; left: 0; top: 0; width: {IW}px; height: {IH}px; transform-origin: 0 0; }}
      #flash {{ position: absolute; inset: 0; background: #ff2a1a; mix-blend-mode: multiply; }}
      #stamp, #broken, .cap {{ position: absolute; inset: 0; pointer-events: none; }}
      #stamp-card {{ position: absolute; top: 300px; left: 50%; margin-left: -330px; width: 660px; padding: 22px 30px 26px;
        background: var(--paper); border: 6px solid var(--ink); border-radius: 22px; box-shadow: 10px 10px 0 var(--ink); text-align: center; }}
      #stamp-who {{ font-family: Nunito, sans-serif; font-weight: 800; font-size: 29px; color: var(--ink); white-space: nowrap; }}
      #stamp-time {{ font-size: 120px; line-height: 1; color: var(--ink); letter-spacing: -2px; margin-top: 6px; }}
      #broken-card {{ position: absolute; top: 660px; left: 250px; width: 470px; padding: 26px; background: var(--paper);
        border: 6px solid var(--ink); border-radius: 22px; box-shadow: 10px 10px 0 var(--ink); text-align: center; }}
      #broken-name {{ font-family: "JetBrains Mono", monospace; font-weight: 700; font-size: 36px; color: var(--ink); margin-top: 10px; }}
      #broken-err {{ font-family: Nunito, sans-serif; font-weight: 800; font-size: 34px; color: var(--red); margin-top: 6px; }}
      .cap-in {{ position: absolute; left: 130px; right: 200px; top: 1150px; text-align: center; }}
      .who {{ font-family: Nunito, sans-serif; font-weight: 900; font-size: 36px; letter-spacing: 1px; text-transform: uppercase;
        -webkit-text-stroke: 8px var(--ink); paint-order: stroke fill; margin-bottom: 6px; }}
      .line {{ font-size: 54px; line-height: 1.15; color: #fff; -webkit-text-stroke: 14px var(--ink); paint-order: stroke fill; }}
      #endcard {{ position: absolute; inset: 0; background: var(--green); color: var(--paper); text-align: center; }}
      #endcard > div {{ left: 130px !important; right: 200px !important; }}
      #end-check {{ position: absolute; top: 330px; margin: 0 auto; width: 220px; height: 220px; border-radius: 50%;
        background: var(--paper); color: var(--green); font-size: 150px; line-height: 220px; border: 8px solid var(--ink); }}
      #end-1 {{ position: absolute; top: 640px; left: 0; right: 0; font-size: 88px; letter-spacing: -2px; }}
      #end-2 {{ position: absolute; top: 800px; left: 0; right: 0; font-family: Nunito, sans-serif; font-weight: 900; font-size: 44px; }}
      #end-3 {{ position: absolute; top: 900px; left: 0; right: 0; font-family: Nunito, sans-serif; font-weight: 800; font-size: 42px; }}
      #end-4 {{ position: absolute; top: 1030px; left: 0; right: 0; font-family: Nunito, sans-serif; font-weight: 700; font-size: 38px; opacity: .9; line-height: 1.3; }}
    </style>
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
print("ok", len(SHOTS), "plans, Entrée", T_ENTREE, "S3", T_S3)
