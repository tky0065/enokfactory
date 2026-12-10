#!/usr/bin/env python3
"""Voix off via VoiceStudio (OmniVoice auto-hébergé) -> voice.mp3 + words.json.

Usage : python3 voicestudio.py <projet> [--gap 0.32] [--only N,M]

- Lit <projet>/script.txt : une ligne = une réplique = une génération.
- Optionnel <projet>/voices.json :
    {"default": "default",
     "lines": {"3": {"voice": "<voice_id ou profile_id>", "tts": "texte prononcé"}}}
  `tts` remplace le texte envoyé (prononciation des sigles), le script garde la forme écrite.
- Config : ~/.config/itfun-video/voicestudio.env (VOICESTUDIO_URL, VOICESTUDIO_KEY).
- Reprise : chaque réplique est gardée dans <projet>/voix/NN.mp3 + NN.json ; une réplique
  déjà générée n'est jamais régénérée (supprimer le fichier pour la refaire, --only pour cibler).
- Sur CPU c'est lent (≈ 90× le temps réel) : lancer en arrière-plan.
"""
import base64, json, os, re, subprocess, sys, time
from pathlib import Path

def env():
    f = Path.home() / ".config/itfun-video/voicestudio.env"
    cfg = {}
    if f.exists():
        for l in f.read_text().splitlines():
            if "=" in l and not l.startswith("#"):
                k, v = l.split("=", 1); cfg[k.strip()] = v.strip()
    cfg.update({k: v for k, v in os.environ.items() if k.startswith("VOICESTUDIO_")})
    if not cfg.get("VOICESTUDIO_URL") or not cfg.get("VOICESTUDIO_KEY"):
        sys.exit("VOICESTUDIO_URL / VOICESTUDIO_KEY manquants (~/.config/itfun-video/voicestudio.env)")
    return cfg["VOICESTUDIO_URL"].rstrip("/"), cfg["VOICESTUDIO_KEY"]

def words_from_alignment(al):
    chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    out, cur, s, e = [], "", None, None
    for c, a, b in zip(chars, st, en):
        if c.isspace():
            if cur: out.append({"w": cur, "s": s, "e": e})
            cur, s = "", None
            continue
        if s is None: s = a
        cur += c; e = b
    if cur: out.append({"w": cur, "s": s, "e": e})
    return out

def generate(url, key, voice, text, dest_json):
    body = json.dumps({"text": text, "language_code": "fr"})
    t = time.time()
    r = subprocess.run(["curl", "-sS", "-m", "3600", "--keepalive-time", "30", "-o", str(dest_json), "-w", "%{http_code}",
                        "-H", f"Authorization: Bearer {key}", "-H", "Content-Type: application/json",
                        f"{url}/elevenlabs/v1/text-to-speech/{voice}/with-timestamps", "-d", body],
                       capture_output=True, text=True)
    if r.stdout.strip() != "200":
        msg = dest_json.read_text()[:300] if dest_json.exists() else r.stderr
        dest_json.unlink(missing_ok=True)
        sys.exit(f"échec HTTP {r.stdout.strip()} : {msg}")
    return time.time() - t

def main():
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    proj = Path(a[0]); gap = 0.32; only = None
    if "--gap" in a: gap = float(a[a.index("--gap") + 1])
    if "--only" in a: only = {int(x) for x in a[a.index("--only") + 1].split(",")}
    url, key = env()
    lines = [l.strip() for l in (proj / "script.txt").read_text().splitlines() if l.strip()]
    vj = proj / "voices.json"
    vcfg = json.loads(vj.read_text()) if vj.exists() else {}
    vdir = proj / "voix"; vdir.mkdir(exist_ok=True)

    for i, line in enumerate(lines, 1):
        lc = vcfg.get("lines", {}).get(str(i), {})
        voice = lc.get("voice", vcfg.get("default", "default"))
        text = lc.get("tts", line)
        j, m = vdir / f"{i:02d}.json", vdir / f"{i:02d}.mp3"
        if only and i in only: j.unlink(missing_ok=True); m.unlink(missing_ok=True)
        if m.exists() and j.exists():
            print(f"[{i:02d}] déjà là"); continue
        print(f"[{i:02d}] {voice} : {text[:60]}…", flush=True)
        dt = generate(url, key, voice, text, j)
        d = json.loads(j.read_text())
        m.write_bytes(base64.b64decode(d["audio_base64"]))
        print(f"      {dt:.0f} s", flush=True)

    # assemblage
    words, off, inputs, filt = [], 0.0, [], []
    for i in range(1, len(lines) + 1):
        m, j = vdir / f"{i:02d}.mp3", vdir / f"{i:02d}.json"
        dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                             "-of", "csv=p=0", str(m)]).strip())
        al = json.loads(j.read_text())
        al = al.get("alignment") or al.get("normalized_alignment")
        for w in words_from_alignment(al):
            if re.fullmatch(r"\[[^\]]*\][.,!?…]*", w["w"]):  # balise [sigh], [laughter]…
                continue
            w["w"] = re.sub(r"\[[^\]]*\]", "", w["w"])
            if re.search(r"[^\W\d_]|\d", w["w"]):
                words.append({"w": w["w"], "s": round(w["s"] + off, 3), "e": round(w["e"] + off, 3)})
        inputs += ["-i", str(m)]
        filt.append(f"[{i-1}:a]aresample=44100,aformat=channel_layouts=mono,apad=pad_dur={gap}[a{i}]")
        off += dur + gap
    n = len(lines)
    fc = ";".join(filt) + ";" + "".join(f"[a{i}]" for i in range(1, n + 1)) + f"concat=n={n}:v=0:a=1[out]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", fc,
                    "-map", "[out]", "-b:a", "192k", str(proj / "voice.mp3")], check=True)
    (proj / "words.json").write_text(json.dumps(words, ensure_ascii=False, indent=0))
    print(f"voice.mp3 ({off:.2f} s), words.json ({len(words)} mots)")

if __name__ == "__main__":
    main()
