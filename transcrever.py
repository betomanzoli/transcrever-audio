import glob, os
from faster_whisper import WhisperModel
m = WhisperModel(os.environ.get("MODELO","medium"), device="cpu", compute_type="int8")
out = ["# Transcrições do lote\n"]
for f in sorted(glob.glob("audio/*.opus")):
    segs, info = m.transcribe(f, language="pt", vad_filter=True)
    out.append(f"\n## {os.path.basename(f)} — {info.duration:.1f} s\n")
    linhas = [f"[{s.start:05.1f}–{s.end:05.1f}] {s.text.strip()}" for s in segs]
    out.append("\n".join(linhas) if linhas else "sem fala")
open("transcricoes.md","w",encoding="utf-8").write("\n".join(out)+"\n")
print("ok", len(out))
