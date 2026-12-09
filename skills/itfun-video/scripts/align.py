#!/usr/bin/env python3
"""Aligne le script sur la voix off -> timeline.json.

Usage : python3 align.py <dossier_projet>

Entrées dans le dossier projet :
  script.txt   une ligne = un paragraphe = une scène (texte affiché en sous-titres)
  voice.mp3    la voix off (ou voice.wav)
  video.json   optionnel : clé "spoken" {mot_affiché: forme_prononcée} pour estimer la durée
  words.json   optionnel : transcription mot à mot [{"w":..,"s":..,"e":..}] ; si présent,
               ses temps sont reportés sur les mots du script (même nombre de mots requis)

Sans words.json : détection des pauses (ffmpeg silencedetect), chaque pause est
accrochée à la ponctuation la plus proche, puis les mots sont répartis au prorata
de leur longueur prononcée. Précis à la phrase près, approximatif dans la phrase.
"""
import json, re, subprocess, sys, pathlib

proj = pathlib.Path(sys.argv[1])
voice = next((proj / n for n in ("voice.mp3", "voice.wav", "voice.m4a") if (proj / n).exists()), None)
if not voice:
    sys.exit("voice.mp3 introuvable dans " + str(proj))
paras = [l.strip() for l in (proj / "script.txt").read_text(encoding="utf-8").splitlines() if l.strip()]
cfg = json.loads((proj / "video.json").read_text(encoding="utf-8")) if (proj / "video.json").exists() else {}
spoken = cfg.get("spoken", {})

dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(voice)],
                           capture_output=True, text=True).stdout.strip())
words = []
for pi, p in enumerate(paras):
    toks = []  # la ponctuation isolée (« : », « ! », « » ») se colle au mot voisin
    for t in p.split():
        if re.search(r"[\wÀ-ÿ]", t) or not toks:
            toks.append(("" if not toks or not toks[-1].endswith("«") else toks.pop() + " ") + t)
        else:
            toks.append(t) if t == "«" else toks.__setitem__(-1, toks[-1] + " " + t)
    for w in toks:
        key = w.strip(" .,:;?!…»«\"'")
        s = spoken.get(w, spoken.get(w.rstrip(" .,:;?!…»«\"'"), spoken.get(key, w)))
        words.append(dict(w=w, p=pi, n=len(re.sub(r"[^\wÀ-ÿ]", "", s)) + 1, k=max(1, sum(1 for x in s.split() if re.search(r"[\wÀ-ÿ]", x))),
                          brk=bool(re.search(r"[.,:;?!…]$", w.rstrip(" »\"'")))))

wj = proj / "words.json"
if wj.exists():
    tw = json.loads(wj.read_text(encoding="utf-8"))
    # on ignore les jetons sans lettre ni chiffre (« : » ! …) renvoyés par certains moteurs
    # balises de direction ElevenLabs ([pause], [laughs]…) ignorées aussi
    tw = [x for x in tw if re.search(r"[\wÀ-ÿ]", str(x.get("w", x.get("text", "")))) and not re.fullmatch(r"\[.*\]", str(x.get("w", x.get("text", ""))).strip())]
    need = sum(w["k"] for w in words)  # un mot du script = autant de jetons que sa prononciation `spoken`
    if len(tw) != need:
        print(f"! words.json a {len(tw)} mots, le script en attend {need} : alignement par pauses utilisé à la place")
    else:
        i = 0
        for w in words:
            a, b = tw[i], tw[i + w["k"] - 1]; i += w["k"]
            w["s"], w["e"] = round(float(a.get("s", a.get("start"))), 3), round(float(b.get("e", b.get("end"))), 3)

if "s" not in words[0]:
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(voice), "-af", "silencedetect=noise=-38dB:d=0.3", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    st = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", out)]
    en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", out)]
    sil = [(a, b) for a, b in zip(st, en) if a > 0.05 and b < dur - 0.05]
    lead = en[0] if st and st[0] <= 0.05 and en else 0.05
    speech_total = dur - sum(b - a for a, b in sil) - lead
    total = sum(w["n"] for w in words)
    def speech_time(t):
        return t - lead - sum(min(b, t) - a for a, b in sil if a < t)
    cum, c = [], 0
    for w in words:
        c += w["n"]; cum.append(c)
    breaks = [i for i, w in enumerate(words) if w["brk"] and i < len(words) - 1]
    # les fins de paragraphe doivent tomber sur une pause : on les privilégie
    para_end = {i for i in range(len(words) - 1) if words[i + 1]["p"] != words[i]["p"]}
    snap = {}
    for a, b in sil:
        pos = speech_time(a) / speech_total * total
        cand = sorted(breaks, key=lambda k: abs(cum[k] - pos) * (0.6 if k in para_end else 1.0))
        for k in cand:
            if k not in snap:
                snap[k] = (a, b); break
    t0, prev = lead, -1
    for k in sorted(snap) + [len(words) - 1]:
        a, b = snap.get(k, (dur - 0.08, dur))
        seg = words[prev + 1:k + 1]; n = sum(w["n"] for w in seg) or 1; t = t0
        for w in seg:
            d = (a - t0) * w["n"] / n; w["s"] = round(t, 3); w["e"] = round(t + d, 3); t += d
        prev, t0 = k, b

para_start = [min(w["s"] for w in words if w["p"] == i) for i in range(len(paras))]
(proj / "timeline.json").write_text(json.dumps(dict(
    words=[{k: w[k] for k in ("w", "p", "s", "e")} for w in words], paras=para_start, duration=dur), ensure_ascii=False), encoding="utf-8")
print(f"timeline.json : {len(words)} mots, {len(paras)} scènes, voix {dur:.2f} s")
for i, p in enumerate(paras):
    print(f"  scène {i:2d} @ {para_start[i]:6.2f}s  {p[:70]}")
