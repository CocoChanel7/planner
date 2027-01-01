#!/bin/bash
# ./build.sh <folge> audio|test|video   z.B. ./build.sh 03-alcatraz test
set -e; R="$(cd "$(dirname "$0")" && pwd)"; F="$R/folgen/$1"; B="$R/build/$1"; mkdir -p "$B"; cd "$B"
export VOICE_DIR="$R/.cache/vits-piper-de_DE-thorsten-high" SUPER_DIR="$R/.cache/sherpa-onnx-supertonic-3-tts-int8-2026-05-11" ASR_DIR="$R/.cache/sherpa-onnx-whisper-small"
cp "$R"/lib/{index.html,base.js,render.js} "$F"/{story.json,scenes.js} .; cp "$R/lib/drei.js" .; grep -q "^// 3D" scenes.js && cp "$R/lib/index3d.html" index.html; if grep -q "^// KLOTZ" scenes.js; then cat "$R/lib/klotz.js" "$F/scenes.js" > scenes.js; fi; if grep -q "^// REAL" scenes.js; then cat "$R/lib/real.js" "$F/scenes.js" > scenes.js; cp "$R/lib/index3d.html" index.html; fi; rm -f voice.json; [ -f "$F/voice.json" ] && cp "$F/voice.json" .; ln -sfn "$R/.cache/node_modules" node_modules
sound(){ M="$F/music.py"; [ -f "$M" ] || M="$R/lib/music_default.py"; python3 "$R/lib/audio.py" "$M"; bash "$R/lib/mix.sh"; ffmpeg -y -loglevel error -i mix.wav -ac 1 -ar 22050 mix_mono.wav; }
case $2 in
 audio) python3 "$R/lib/tts.py";;
 test) rm -f t_*.jpg; node render.js test ${3:-.62}; ffmpeg -y -loglevel error -framerate 1 -i t_%02d.jpg -vf scale=330:-1,tile=6x3 -frames:v 1 sheet.jpg;;
 video) rm -f part*.mp4; for i in 0 1 2 3; do node render.js full $i 4 & done; sound; wait
  for i in 0 1 2 3; do ffprobe -v error part$i.mp4 || { echo "ABBRUCH: Teil $i fehlt"; exit 1; }; done
  for i in 0 1 2 3; do echo "file part$i.mp4"; done > l.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i mix.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$1.mp4"
  ffmpeg -y -loglevel error -i "$1.mp4" -vf fps=1/3.2,scale=240:-1,tile=8x5 -frames:v 1 sheet2.jpg & python3 "$R/lib/asr.py" 2>/dev/null; wait; ls -la "$B/$1.mp4";;
esac
