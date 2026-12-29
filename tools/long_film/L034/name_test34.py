"""Pronunciation test for L034: Chatterbox voices each phrase, Whisper small.en and medium.en (beam 5, word times) hear it."""
import json, os, sys
import numpy as np, torch, torchaudio
from chatterbox.tts import ChatterboxTTS
from faster_whisper import WhisperModel
torch.set_num_threads(int(os.environ.get("NT", "4")))
OUT = "/tmp/claude-0/s/304593061043/scratchpad/L034/names"
os.makedirs(OUT, exist_ok=True)
P = [
 "Last year, Nike sold about forty-six billion dollars' worth of shoes, clothes and gear.",
 "Last year, Nykee sold about forty-six billion dollars' worth of shoes, clothes and gear.",
 "The brand was named Nike, after the Greek goddess of victory.",
 "He won the right to sell Onitsuka Tiger running shoes in the western United States.",
 "His partner was his old college track coach, Bill Bowerman.",
 "A Japanese trading company, Nissho Iwai, began financing its shoe orders.",
 "A Japanese trading company, Nissho Ee-wai, began financing its shoe orders.",
 "That famous Swoosh logo? A design student sent an invoice for thirty-five dollars.",
 "Often from the trunk of his Plymouth Valiant, at track meets.",
 "Bill Bowerman coached track at the University of Oregon in Eugene.",
 "In October nineteen eighty-four, it signed a rookie named Michael Jordan.",
 "His Japanese partners expected a real company, so he named one: Blue Ribbon Sports.",
 "In fiscal twenty twenty-six, the year to May thirty-first, revenue was about forty-six point four billion dollars.",
 "Portland's K G W reports a settlement of about four hundred thousand dollars.",
]
if len(sys.argv) > 1:
    P = [l for l in open(sys.argv[1]).read().splitlines() if l.strip()]
tag = sys.argv[2] if len(sys.argv) > 2 else "n"
tts = ChatterboxTTS.from_pretrained(device="cpu")
small = WhisperModel("small.en", device="cpu", compute_type="int8")
med = WhisperModel("medium.en", device="cpu", compute_type="int8")
res = []
for i, p in enumerate(P):
    torch.manual_seed(7000 + i)
    w = tts.generate(p, exaggeration=0.5, cfg_weight=0.5, temperature=0.7)
    torchaudio.save(f"{OUT}/{tag}{i:02d}.wav", w, tts.sr)
    x = torchaudio.functional.resample(w, tts.sr, 16000).squeeze(0).numpy().astype(np.float32)
    x = np.concatenate([np.zeros(8000, np.float32), x, np.zeros(8000, np.float32)])
    hs = " ".join(s.text for s in small.transcribe(x, language="en", beam_size=5)[0]).strip()
    segs = list(med.transcribe(x, language="en", beam_size=5, word_timestamps=True)[0])
    hm = " ".join(s.text for s in segs).strip()
    words = [(round(wd.start - 0.5, 2), round(wd.end - 0.5, 2), wd.word, round(wd.probability, 2)) for s in segs for wd in s.words]
    res.append(dict(say=p, small=hs, medium=hm, words=words))
    print(f"{i:2d} SAY  {p}\n   SMALL {hs}\n   MED   {hm}\n   W {[(w_[2], w_[3]) for w_ in words if w_[3] < 0.9]}", flush=True)
json.dump(res, open(f"{OUT}/{tag}_names.json", "w"), indent=1)
