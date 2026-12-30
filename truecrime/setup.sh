#!/bin/bash
# Einmal pro Umgebung: Stimme (CC0), Spracherkennung und Schriften laden (nach .cache, nicht im Git)
cd "$(dirname "$0")" && mkdir -p .cache && cd .cache || exit 1
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
W=sherpa-onnx-whisper-small; V=vits-piper-de_DE-thorsten-high
[ -f $V/.ok ] || { curl -sSL $R/tts-models/$V.tar.bz2 | tar xj && touch $V/.ok; } &
P=sherpa-onnx-supertonic-3-tts-int8-2026-05-11   # lebendigere Stimmen (Code MIT)
[ -f $P/.ok ] || { curl -sSL $R/tts-models/$P.tar.bz2 | tar xj && touch $P/.ok; } &
# nur die drei benoetigten Dateien; tar stoppt, sobald sie da sind
[ -f $W/.ok ] || { curl -sL $R/asr-models/$W.tar.bz2 | tar xj --occurrence=1 $W/small-{encoder.int8.onnx,decoder.int8.onnx,tokens.txt} && touch $W/.ok; } &
pip install -q "sherpa-onnx<2" soundfile numpy 2>/dev/null &
cp ../lib/package.json . && npm i --silent && echo "export * from 'three';export {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js'" > e.js && npx esbuild e.js --bundle --minify --format=iife --global-name=THREE --outfile=node_modules/three-bundle.js --log-level=error & wait
for f in $V/.ok $W/.ok $P/.ok node_modules/@fontsource/anton; do [ -e $f ] || { echo "FEHLT: $f - setup.sh erneut starten"; exit 1; }; done
python3 -c "import sherpa_onnx,soundfile" && echo bereit
