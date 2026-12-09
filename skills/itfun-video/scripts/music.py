#!/usr/bin/env python3
"""Musique de fond + bruitages synthétisés, calés sur les scènes -> music.wav.

Usage : python3 music.py <dossier_projet> [--mood tech|tension|chill]
Lit events.json (écrit par render.js) : début de chaque scène, flash/impact/glitch, durée totale.
Aucune banque de sons requise : tout est généré (numpy). Remplacer par une vraie musique
libre de droits si l'utilisateur en fournit une (music.wav dans le dossier projet).
"""
import json, sys, wave, pathlib
import numpy as np

proj = pathlib.Path(sys.argv[1])
mood = sys.argv[sys.argv.index("--mood") + 1] if "--mood" in sys.argv else "tech"
ev = json.loads((proj / "events.json").read_text())
SR = 44100; END = ev["end"]; N = int(SR * END)
out = np.zeros((N, 2)); rng = np.random.default_rng(7)
starts = [s["s"] for s in ev["scenes"]]

BPM = {"tech": 118, "tension": 96, "chill": 88}[mood]; beat = 60 / BPM; bar = beat * 4
mid = lambda n: 440 * 2 ** ((n - 69) / 12)
prog = {"tech": [[57, 60, 64], [53, 57, 60], [48, 52, 55, 60], [55, 59, 62]],
        "tension": [[57, 60, 64], [58, 62, 65], [57, 60, 64], [56, 59, 64]],
        "chill": [[60, 64, 67, 71], [57, 60, 64, 67], [53, 57, 60, 64], [55, 59, 62, 65]]}[mood]
saw = lambda f, t: 2 * ((t * f) % 1) - 1
smooth = lambda x, k: np.convolve(x, np.ones(k) / k, "same")

def add(sig, start, pan=0.0, g=1.0):
    i = int(start * SR); j = min(N, i + len(sig))
    if j <= i or i < 0: return
    s = sig[:j - i] * g; out[i:j, 0] += s * (1 - pan); out[i:j, 1] += s * (1 + pan)

pad = np.zeros(N)
for k in range(int(END / (bar * 2)) + 1):
    L = int(bar * 2 * SR); tt = np.arange(L) / SR
    env = np.minimum(1, tt / .6) * np.minimum(1, (bar * 2 - tt) / .6)
    sig = sum(saw(mid(n), tt) + saw(mid(n) * 1.004, tt + .3) for n in prog[k % 4]) / 6 * env
    i = int(k * bar * 2 * SR); j = min(N, i + L); pad[i:j] += sig[:j - i]
pad = smooth(pad, 40); out[:, 0] += pad * .35; out[:, 1] += pad * .35

drop = starts[1] if len(starts) > 1 else 0
L = int(.35 * SR); tt = np.arange(L) / SR
kick = np.sin(2 * np.pi * np.cumsum(50 + 90 * np.exp(-tt * 30)) / SR) * np.exp(-tt * 9)
H = rng.standard_normal(int(.06 * SR)); H = (H - smooth(H, 4)) * np.exp(-np.arange(len(H)) / SR * 70)
t = drop
while t < END - 3:
    add(kick, t, g=.9 if mood != "chill" else .5); add(H, t + beat / 2, pan=.3, g=.22); t += beat
for k in range(int((END - drop) / (bar * 2)) + 1):
    r = prog[k % 4][0] - 24
    for e in range(16):
        s = drop + k * bar * 2 + e * beat / 2
        if s > END - 3: break
        L = int(beat / 2 * SR); tt = np.arange(L) / SR
        add((np.sin(2 * np.pi * mid(r) * tt) + .3 * saw(mid(r), tt)) * np.exp(-tt * 6), s, g=.35)
        n = prog[k % 4][e % len(prog[k % 4])] + 12; L2 = int(.25 * SR); t2 = np.arange(L2) / SR
        add(np.sin(2 * np.pi * mid(n) * t2) * np.exp(-t2 * 14), s, pan=(-.4 if e % 2 else .4), g=.1)

def whoosh(d=.5):
    L = int(d * SR); tt = np.arange(L) / SR
    return smooth(rng.standard_normal(L), 6) * np.sin(np.pi * tt / d) ** 2
def impact():
    L = int(1.8 * SR); tt = np.arange(L) / SR
    return np.sin(2 * np.pi * np.cumsum(40 + 60 * np.exp(-tt * 8)) / SR) * np.exp(-tt * 2.5) + smooth(rng.standard_normal(L), 3) * np.exp(-tt * 5) * .4
def glitch():
    L = int(.4 * SR); g = np.sign(np.sin(2 * np.pi * 220 * np.arange(L) / SR)) * (rng.random(L) > .5)
    return g * np.repeat(rng.random(L // 800 + 1) > .4, 800)[:L] * .5

for i, sc in enumerate(ev["scenes"]):
    if i: add(whoosh(), sc["s"] - .25, g=.35)
    if sc["flash"] or sc["impact"]: add(impact(), sc["s"], g=.9)
    if sc["glitch"]: add(glitch(), sc["s"], g=.6)

fl = int(2.5 * SR); out[-fl:] *= np.linspace(1, 0, fl)[:, None]
out /= np.abs(out).max() * 1.05
with wave.open(str(proj / "music.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print(f"music.wav ({mood}, {END:.1f} s)")
