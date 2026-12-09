#!/usr/bin/env bash
# Mixe voix + musique (ducking), normalise à -14 LUFS et assemble la vidéo finale.
# Usage : bash build.sh <dossier_projet> [nom_sortie.mp4]
# Entrées : voice.mp3, music.wav, video_silent.mp4, events.json (offset et durée).
set -euo pipefail
P="$(cd "$1" && pwd)"; OUT="${2:-final.mp4}"
VOICE=""; for f in "$P"/voice.mp3 "$P"/voice.wav "$P"/voice.m4a; do [ -f "$f" ] && { VOICE=$f; break; }; done
read -r OFFMS END < <(python3 -c "import json;e=json.load(open('$P/events.json'));print(int(e['offset']*1000),e['end'])")
ffmpeg -hide_banner -loglevel error -y -i "$VOICE" -i "$P/music.wav" -filter_complex \
 "[0:a]aresample=44100,adelay=${OFFMS}|${OFFMS},highpass=f=80,acompressor=threshold=-18dB:ratio=3:attack=5:release=80,apad=whole_dur=${END},asplit=2[v][sc];\
[1:a]volume=0.32[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=300[md];\
[v][md]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9" \
 -ar 48000 -c:a aac -b:a 192k "$P/mix.m4a"
ffmpeg -hide_banner -loglevel error -y -i "$P/video_silent.mp4" -i "$P/mix.m4a" -map 0:v -map 1:a -c copy -shortest -movflags +faststart "$P/$OUT"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$P/$OUT" | xargs printf "%s : %.1f s\n" "$P/$OUT"
