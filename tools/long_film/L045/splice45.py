"""Re-voice ONE line of films/L045_car_true_cost alone and splice it into its take (L030-L032's method: the same voice settings,
seed 1000 x id + 10 + attempt (+ an offset), Whisper small.en (beam 1, as tools/chatterbox_film.py hears) and medium.en
(beam 5) both checked; the line's speech span inside its take (from audio/lines/split_report.json) is replaced and the
take's pauses kept). The old take is backed up to scratchpad/L045/takes_v1/ once.
  /home/user/tts-venv/bin/python splice44.py ID [seed_offset]
Then: KEEP_TAKES=1 tools/film_build.sh films/L045_car_true_cost voice ; python3 films/_kit/word_times.py films/L045_car_true_cost"""
import difflib, json, os, re, shutil, subprocess, sys, tempfile
import numpy as np, torch, torchaudio
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
P = "/home/user/money-channel/films/L045_car_true_cost"
BK = "/tmp/claude-0/s/304593061043/scratchpad/L045/takes_v1"
lid = int(sys.argv[1]); off = int(sys.argv[2]) if len(sys.argv) > 2 else 0
script = json.load(open(f"{P}/script.json"))
line = take = None
for t in script["takes"]:
    for l in t["lines"]:
        if l["id"] == lid:
            line, take = l, t["take"]
vcfg = json.load(open("/home/user/money-channel/films/_kit/voice.json"))
NUMW = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
           "seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million "
           "billion trillion percent point dollars dollar cents cent and a".split())
def norm(s):
    s = s.lower().replace("-", " ")
    for a_, b_ in (("triple a", "aaa"), ("eye see cars", "iseecars"), ("icy cars", "iseecars"), ("ic cars", "iseecars"),
                   ("i see cars", "iseecars"), (" slash ", " "), ("u.s.", "us"), ("edmonds", "edmunds"), ("kelly", "kelley")):
        s = s.replace(a_, b_)                                       # L045: the respelled names as Whisper writes them
    toks = re.sub(r"[^a-z0-9$%., ]", " ", s).split()
    return [t.strip(".,") for t in toks if t.strip(".,") and t.strip(".,") not in NUMW and not re.search(r"[0-9$%]", t)]
torch.set_num_threads(4)
tts = ChatterboxTTS.from_pretrained(device="cpu")
small = WhisperModel("small.en", device="cpu", compute_type="int8")
med = WhisperModel("medium.en", device="cpu", compute_type="int8")
def trim(w, sr):
    x = w.squeeze(0).numpy(); nz = np.flatnonzero(np.abs(x) > 0.01)
    if len(nz): x = x[max(0, nz[0] - int(0.03 * sr)): nz[-1] + int(0.10 * sr)]
    return torch.from_numpy(x).unsqueeze(0)
text = line["spoken"]
best = None
tried = []
for k in range(4):
    torch.manual_seed(1000 * lid + 10 + off + k)
    w = trim(tts.generate(text, exaggeration=vcfg["exaggeration"], cfg_weight=vcfg["cfg_weight"], temperature=vcfg["temperature"]), tts.sr)
    x = torchaudio.functional.resample(w, tts.sr, 16000).squeeze(0).numpy().astype(np.float32)
    hs = " ".join(s.text for s in small.transcribe(x, language="en", beam_size=1)[0]).strip()
    xp = np.concatenate([np.zeros(8000, np.float32), x, np.zeros(8000, np.float32)])
    hm = " ".join(s.text for s in med.transcribe(xp, language="en", beam_size=5)[0]).strip()
    rs = difflib.SequenceMatcher(None, norm(text), norm(hs)).ratio()
    rm = difflib.SequenceMatcher(None, norm(text), norm(hm)).ratio()
    print(f"attempt {k}: small {rs:.2f} [{hs}] | medium {rm:.2f} [{hm}] | {w.shape[-1] / tts.sr:.2f} s", flush=True)
    tried.append((w, rs, rm, hs, hm, k))
    if best is None or min(rs, rm) > min(best[1], best[2]):
        best = (w, rs, rm, hs, hm, k)
    if rs >= 0.95 and rm >= 0.95:
        break
w, rs, rm, hs, hm, k = best
REQ = os.environ.get("REQUIRE", "").lower()          # (L035/L036) a word both models must hear, else nothing is spliced
if REQ:
    alts = REQ.split("|")                            # (L039) REQUIRE="paise|say": any one of the words, in both models
    ok = [b for b in tried if any(r in b[3].lower() for r in alts) and any(r in b[4].lower() for r in alts)]
    if not ok:
        print(f"no attempt heard {REQ!r} in both models: NOTHING spliced"); sys.exit(0)
    w, rs, rm, hs, hm, k = max(ok, key=(lambda b: (b[2], b[1])) if os.environ.get("CHOOSE") == "medium" else (lambda b: min(b[1], b[2])))
print(f"chosen attempt {k}: small {rs:.2f}, medium {rm:.2f}")
os.makedirs(BK, exist_ok=True)
src = f"{P}/audio/takes/{take}.wav"
if not os.path.exists(f"{BK}/{take}.wav"):
    shutil.copy(src, f"{BK}/{take}.wav")
rep = {r["id"]: r for r in json.load(open(f"{P}/audio/lines/split_report.json"))}[lid]
tk, sr = torchaudio.load(src)
x = tk.squeeze(0).numpy()
a, b = int(rep["start"] * sr), int(rep["end"] * sr)
seg = x[a:b]
nz = np.flatnonzero(np.abs(seg) > 0.01)
s0, s1 = a + max(0, nz[0] - int(0.03 * sr)), a + nz[-1] + int(0.10 * sr)
new = torchaudio.functional.resample(w, tts.sr, sr).squeeze(0).numpy()
out = np.concatenate([x[:s0], new, x[s1:]])
torchaudio.save(src, torch.from_numpy(out).unsqueeze(0), sr)
print(f"spliced line {lid} into {take}: old speech {s0 / sr:.2f}-{s1 / sr:.2f} s ({(s1 - s0) / sr:.2f} s) -> new {len(new) / sr:.2f} s")
vc = f"{P}/audio/voice_check.json"
rows = json.load(open(vc)) if os.path.exists(vc) else []
rows = [r for r in rows if r[0] != lid] + [[lid, round(rs, 2), True, text, hs]]
rows.sort(key=lambda r: r[0])
json.dump(rows, open(vc, "w"), indent=1)
