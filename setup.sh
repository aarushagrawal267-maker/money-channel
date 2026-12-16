#!/usr/bin/env bash
# Install everything the video pipeline needs in a fresh session.
set -euo pipefail
cd "$(dirname "$0")"
# Install for the exact python3 the pipeline runs with (pip3 can belong to a different Python),
# and make sure Pillow is built for it (a system copy for another version breaks rendering).
python3 -m pip install -q kokoro-onnx soundfile faster-whisper numpy google-api-python-client google-auth-oauthlib "rembg[cpu]"
python3 -m pip install -q --force-reinstall --no-deps pillow
python3 -c "import PIL.ImageFont, kokoro_onnx, faster_whisper, googleapiclient" || { echo "Setup check failed"; exit 1; }
mkdir -p models
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  # re-download if missing or suspiciously small (a failed or HTML error download)
  if [ ! -s "models/$f" ] || [ "$(stat -c %s "models/$f")" -lt 10000000 ]; then
    curl -fsSL --max-time 900 -o "models/$f.part" \
      "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f" && mv "models/$f.part" "models/$f"
  fi
  [ "$(stat -c %s "models/$f" 2>/dev/null || echo 0)" -ge 10000000 ] || { echo "Model download failed: $f"; exit 1; }
done
ls /usr/share/fonts/opentype/inter/InterDisplay-Black.otf >/dev/null 2>&1 || \
  { apt-get install -y -q fonts-inter >/dev/null 2>&1 || echo "WARNING: Inter fonts missing (apt install fonts-inter)"; }
# cinematic-film skill (.claude/skills/cinematic-film): Skia film engine; skia needs libEGL
python3 -m pip install -q skia-python || echo "WARNING: skia-python not installed (cinematic-film skill)"
python3 -c "import skia" 2>/dev/null || { apt-get install -y -q libegl1 libgl1 >/dev/null 2>&1 || \
  (apt-get update -q >/dev/null 2>&1 && apt-get install -y -q libegl1 libgl1 >/dev/null 2>&1) || echo "WARNING: libegl1 missing"; }
# natural narrator for films (Chatterbox, owner asked for a human-sounding voice, 16 Dec 2026): own venv, CPU torch
if [ ! -x /home/user/tts-venv/bin/python ] || ! /home/user/tts-venv/bin/python -c "import chatterbox, faster_whisper" 2>/dev/null; then
  python3 -m venv /home/user/tts-venv
  /home/user/tts-venv/bin/pip install -q --upgrade pip
  /home/user/tts-venv/bin/pip install -q torch torchaudio --index-url https://download.pytorch.org/whl/cpu
  /home/user/tts-venv/bin/pip install -q chatterbox-tts faster-whisper soundfile || echo "WARNING: chatterbox voice not installed"
fi
echo "Setup complete."
