"""(L045 copy of tools/chatterbox_film.py: norm() maps the respelled names to what Whisper writes: Triple A -> AAA, Eye-See-Cars -> iSeeCars, "slash" in twenty slash four slash ten, U.S. -> US.) Natural (human-sounding) narration for a cinematic film with Chatterbox (owner, 16 Dec 2026: "use a human
voice over if possible"). Writes films/<id>/audio/takes/<take>.wav for every take in script.json, one line at a
time, each line checked with Whisper and re-generated (new seed) if words were dropped or garbled.

  /home/user/tts-venv/bin/python tools/chatterbox_film.py films/<id> [--only TAKE,TAKE]

Chatterbox lives in its own venv (/home/user/tts-venv: torch + chatterbox-tts; setup.sh installs it). Output is
not deterministic between seeds, so the takes are committed with the film (audio/takes/*.wav) once they pass."""
import argparse, difflib, json, os, re, subprocess, sys, tempfile
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("project"); ap.add_argument("--only", default="")
ap.add_argument("--pause", type=float, default=0.65)
a = ap.parse_args()
proj = os.path.abspath(a.project)
script = json.load(open(os.path.join(proj, "script.json")))
vcfg = json.load(open("/home/user/money-channel/films/_kit/voice.json"))
only = {x for x in a.only.split(",") if x}
import torch, torchaudio
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
torch.set_num_threads(4)
tts = ChatterboxTTS.from_pretrained(device="cpu")
asr = WhisperModel("small.en", device="cpu", compute_type="int8")
prompt = vcfg.get("prompt")            # optional reference voice clip (wav) for a consistent narrator
if prompt and not os.path.isabs(prompt):
    prompt = os.path.join("/home/user/money-channel", prompt)
NUMW = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
           "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million "
           "billion trillion percent point dollars dollar cents cent and a".split())
def norm(s):
    """Words to compare: number words (expected) and digit tokens (Whisper writes 35%, $1,000) are left out, so a
    correct number never counts as a mismatch; everything else must match."""
    s = s.lower().replace("-", " ")
    for a, b in (("triple a", "aaa"), ("eye see cars", "iseecars"), ("icy cars", "iseecars"), ("ic cars", "iseecars"),
                 ("i see cars", "iseecars"), (" slash ", " "), ("u.s.", "us"), ("edmonds", "edmunds"), ("kelly", "kelley")):
        s = s.replace(a, b)
    toks = re.sub(r"[^a-z0-9$%., ]", " ", s).split()
    return [t.strip(".,") for t in toks if t.strip(".,") and t.strip(".,") not in NUMW and not re.search(r"[0-9$%]", t)]

def hear(wav, sr):
    x = torchaudio.functional.resample(wav, sr, 16000).squeeze(0).numpy().astype(np.float32)
    segs, _ = asr.transcribe(x, language="en", beam_size=1)
    return " ".join(s.text for s in segs)

def trim(w, sr):
    x = w.squeeze(0).numpy(); nz = np.flatnonzero(np.abs(x) > 0.01)
    if len(nz): x = x[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.10 * sr)]
    return torch.from_numpy(x).unsqueeze(0)

tdir = os.path.join(proj, "audio", "takes"); os.makedirs(tdir, exist_ok=True)
report = []
for take in script["takes"]:
    if only and take["take"] not in only:
        continue
    parts = []
    for li, line in enumerate(take["lines"]):
        text = line["spoken"].strip()
        best = None
        for attempt in range(4):
            torch.manual_seed(1000 * line["id"] + attempt)
            kw = dict(exaggeration=vcfg.get("exaggeration", 0.5), cfg_weight=vcfg.get("cfg_weight", 0.5),
                      temperature=vcfg.get("temperature", 0.7))
            if prompt: kw["audio_prompt_path"] = prompt
            w = trim(tts.generate(text, **kw), tts.sr)
            heard = hear(w, tts.sr)
            r = difflib.SequenceMatcher(None, norm(text), norm(heard)).ratio()
            dur = w.shape[-1] / tts.sr
            words = len(text.split())
            ok_len = 0.18 * words < dur < 0.75 * words + 1.0          # catches babble / runaway generations
            if best is None or (r, ok_len) > (best[1], best[3]):
                best = (w, r, heard, ok_len)
            if r >= 0.9 and ok_len:
                break
        w, r, heard, ok_len = best
        report.append((line["id"], round(r, 2), ok_len, text, heard))
        print(f"line {line['id']:3d} match {r:.2f}{'' if ok_len else ' LENGTH?'}  {text[:60]}", flush=True)
        parts.append(w)
        if li < len(take["lines"]) - 1:
            parts.append(torch.zeros(1, int(tts.sr * a.pause)))
    raw = os.path.join(tempfile.mkdtemp(), "take.wav")
    torchaudio.save(raw, torch.cat(parts, dim=-1), tts.sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-ar", "48000", "-ac", "1",
                    os.path.join(tdir, take["take"] + ".wav")], check=True)
json.dump(report, open(os.path.join(proj, "audio", "voice_check.json"), "w"), indent=1)
bad = [x for x in report if x[1] < 0.85 or not x[2]]
print(f"{len(report)} lines, {len(bad)} below 0.85 or odd length" + "".join(f"\n  {b[0]}: {b[3]!r} -> {b[4]!r}" for b in bad))
