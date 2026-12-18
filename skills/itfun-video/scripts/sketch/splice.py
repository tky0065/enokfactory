# usage: python3 scripts/sketch/splice.py <projet> "S,L,S+L,..." "silences avant chaque réplique"   (S+L = répliques dites ensemble)
# lit <projet>/voix/lines.json et voix/<V>.wav ; écrit assets/audio/dialogue.mp3 et voix/timing.json
# Coupe chaque réplique dans le vrai silence le plus proche (les horodatages ElevenLabs dérivent parfois de 0,2 s).
import json, wave, array, subprocess, sys, os
proj, order, gaps = sys.argv[1], sys.argv[2].split(","), [float(x) for x in sys.argv[3].split(",")]
os.chdir(proj); L = json.load(open("voix/lines.json")); SR = 44100
src = {v: array.array("h", wave.open(f"voix/{v}.wav").readframes(10**9)) for v in L}
dur = {v: len(src[v]) / SR for v in L}
def quiet(x, t0, t1, dflt):
    # time of lowest 15ms energy in [t0,t1] (search on 5ms steps)
    best, bt = None, dflt; t = t0
    while t <= t1:
        i = int(t*SR); seg = x[i:i+int(0.015*SR)]
        if seg:
            e = sum(abs(z) for z in seg[::4]) / len(seg[::4])
            if best is None or e < best: best, bt = e, t + 0.0075
        t += 0.005
    return bt
def runs(x):
    # silent runs (>=70ms, mean |x| < 25 over 10ms windows)
    w = int(0.01*SR); out = []; st = None
    for i in range(0, len(x) - w, w):
        q = sum(abs(z) for z in x[i:i+w:3]) / len(x[i:i+w:3]) < 25
        if q and st is None: st = i / SR
        if not q and st is not None:
            if i / SR - st >= 0.07: out.append((st, i / SR))
            st = None
    return out
RUNS = {v: runs(src[v]) for v in L}
def gap(v, mid, lo, hi):
    c = [r for r in RUNS[v] if abs((r[0]+r[1])/2 - mid) < 0.55 and lo <= (r[0]+r[1])/2 <= hi]
    return min(c, key=lambda r: abs((r[0]+r[1])/2 - mid)) if c else None
idx = {v: 0 for v in L}; parts = []; lines_out = []; t = 0.0
for i, tok in enumerate(order):
    t += gaps[i]; ends = []; group = []
    for v in tok.split("+"):
        k = idx[v]; idx[v] += 1; ln = L[v]
        a = 0.0 if k == 0 else (ln[k-1][-1][2] + ln[k][0][1]) / 2
        b = dur[v] if k == len(ln) - 1 else (ln[k][-1][2] + ln[k+1][0][1]) / 2
        a = max(a, ln[k][0][1] - 0.12); b = min(b, ln[k][-1][2] + 0.18)
        if k < len(ln) - 1:
            r = gap(v, (ln[k][-1][2] + ln[k+1][0][1]) / 2, ln[k][-1][1], ln[k+1][0][1] + 0.15)
            if r: b = r[0] + 0.05
        if k > 0:
            r = gap(v, (ln[k-1][-1][2] + ln[k][0][1]) / 2, ln[k-1][-1][1], ln[k][0][1] + 0.15)
            if r: a = r[1] - 0.05
        parts.append((v, a, b, t)); ends.append(b - a)
        group.append({"who": v, "words": [{"w": w, "s": round(t + s - a, 3), "e": round(t + e - a, 3)} for w, s, e in ln[k]]})
    lines_out.append({"n": i + 1, "who": tok, "start": round(t, 3), "end": round(t + max(ends), 3), "voices": group})
    t += max(ends)
total = t + 0.3; acc = [0] * int(total * SR)
for v, a, b, st in parts:
    seg = src[v][int(a*SR):int(b*SR)]; n = len(seg); f = int(0.012*SR); o = int(st*SR)
    g = 0.8 if any(p[3] == st and p[0] != v for p in parts) else 1.0
    for j in range(n): acc[o+j] += seg[j] * g * min(1, j/f, (n-1-j)/f)
out = array.array("h", (max(-32767, min(32767, int(x))) for x in acc))
w = wave.open("voix/dialogue.wav", "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(out.tobytes()); w.close()
os.makedirs("assets/audio", exist_ok=True)
subprocess.run([os.path.expanduser("~/.local/bin/ffmpeg"), "-y", "-v", "error", "-i", "voix/dialogue.wav", "-b:a", "192k", "assets/audio/dialogue.mp3"], check=True)
json.dump(lines_out, open("voix/timing.json", "w"), ensure_ascii=False, indent=1)
for l in lines_out: print(l["n"], l["who"], l["start"], l["end"], " ".join(x["w"] for x in l["voices"][0]["words"]))
print("durée", round(total, 2))
