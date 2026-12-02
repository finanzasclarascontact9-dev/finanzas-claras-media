#!/usr/bin/env bash
# Instala el entorno de clonación de voz (Chatterbox Multilingual, MIT). Necesita acceso a pypi y huggingface.co / *.hf.co.
set -euo pipefail
V="${VOZ_ENV:-$HOME/voz-env}"
if [ ! -x "$V/bin/python" ] || ! "$V/bin/python" -c "import chatterbox,perth,faster_whisper" 2>/dev/null; then
  command -v uv >/dev/null || pip install --break-system-packages -q uv
  uv venv -q -p 3.11 "$V"
  VIRTUAL_ENV="$V" uv pip install -q torch==2.6.0 torchaudio==2.6.0 --index-url https://download.pytorch.org/whl/cpu 2>/dev/null || true
  VIRTUAL_ENV="$V" uv pip install -q chatterbox-tts "setuptools<70" soundfile faster-whisper
fi
echo "$V/bin/python"
