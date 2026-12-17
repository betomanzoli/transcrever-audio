import glob, os, subprocess
import numpy as np
from faster_whisper import WhisperModel

def carregar(f):
    # decodifica com o ffmpeg do sistema (evita a incompatibilidade do PyAV)
    raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", f, "-f", "s16le",
                          "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0

m = WhisperModel(os.environ.get("MODELO", "medium"), device="cpu", compute_type="int8")
out = ["# Transcrições do lote\n"]
for f in sorted(glob.glob("audio/*.opus")):
    a = carregar(f)
    segs, info = m.transcribe(a, language=None, vad_filter=True)
    out.append(f"\n## {os.path.basename(f)} — {len(a)/16000:.1f} s — idioma {info.language}\n")
    linhas = [f"[{s.start:05.1f}–{s.end:05.1f}] {s.text.strip()}" for s in segs]
    out.append("\n".join(linhas) if linhas else "sem fala")
open("transcricoes.md", "w", encoding="utf-8").write("\n".join(out) + "\n")
print("ok", len(out))
