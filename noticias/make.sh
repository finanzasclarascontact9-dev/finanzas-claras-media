#!/usr/bin/env bash
# Genera el video diario de MONE. Uso: bash make.sh episode.json salida.mp4
# Gratis: Kokoro (voz), música y efectos por código, iconos 3D Fluent Emoji (MIT), GSAP + Playwright (animación), ffmpeg (mezcla).
set -euo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; EP="$(realpath "$1")"; OUT="$(realpath -m "$2")"
W="${MONE_WORKDIR:-$(mktemp -d /tmp/mone_XXXX)}"; mkdir -p "$W"; export KOKORO_DIR="${KOKORO_DIR:-$HOME/kokoro}"
# dependencias (rápido si ya están)
python3 -c "import kokoro_onnx,soundfile,scipy" 2>/dev/null || pip install --break-system-packages -q kokoro-onnx soundfile scipy
mkdir -p "$KOKORO_DIR"
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s "$KOKORO_DIR/$f" ] || curl -sSL -o "$KOKORO_DIR/$f" "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f"; done
cd "$HERE"; [ -d node_modules/gsap ] && [ -d node_modules/playwright ] && [ -d node_modules/@iconify-json/fluent-emoji ] || npm i --no-save --silent gsap playwright@1.63.0 @iconify-json/fluent-emoji >/dev/null 2>&1
node -e "require('playwright').chromium.launch().then(b=>b.close())" 2>/dev/null || npx playwright install chromium >/dev/null 2>&1
if [ -n "${MONE_VOZ_REF:-}" ]; then   # voz clonada del creador (referencia .wav preparada con voz_clon.py --ref)
  PYV="$(bash "$HERE/setup_voz.sh" | tail -1)"; REF="$(realpath "$MONE_VOZ_REF")"
  for k in $(seq 1 40); do   # lotes de 4 frases por proceso (evita que se acabe la memoria en videos largos)
    if "$PYV" "$HERE/voz_clon.py" "$EP" "$W" "$REF"; then break; fi
    N=$(python3 -c "import json;print(len(json.load(open('$EP'))['lines']))"); [ "$(ls "$W"/assets/l[0-9]*.wav 2>/dev/null | grep -c 'l[0-9]*\.wav$')" -ge "$N" ] && break
  done
else python3 tts.py "$EP" "$W"; fi
python3 build.py "$EP" "$W"
TOT=$(python3 -c "import json;print(json.load(open('$W/timing.json'))['total'])")
(cd "$W" && python3 "$HERE/music.py" "$TOT" >/dev/null)
python3 "$HERE/sfx.py" "$W" "$TOT" >/dev/null
node render.js "$W"
FO=$(python3 -c "print(round($TOT-2,2))")
ffmpeg -v error -y -i "$W/video.mp4" -i "$W/assets/voice.wav" -i "$W/assets/music.wav" -i "$W/assets/sfx.wav" -filter_complex \
"[3:a]volume=0.5[fx];[1:a]aresample=44100,aformat=channel_layouts=stereo,apad=whole_dur=$TOT,volume=1.6,asplit[v1][v2];[2:a]volume=0.22,atrim=0:$TOT,afade=t=out:st=$FO:d=2[m];[m][v1]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[md][v2][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "${OUT%.mp4}_tmp.mp4"
mv "${OUT%.mp4}_tmp.mp4" "$OUT"; echo "LISTO $OUT ($TOT s) trabajo en $W"
