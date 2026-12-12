"""Voce italiana per i Reel omino: Kokoro-82M (Apache 2.0, vedi reels/LICENZE_VOCE.md), voce if_sara o im_nicola.
Legge SUBS (e SPOKEN, se c'e') dallo script del Reel e mette ogni frase all'inizio del suo sottotitolo;
se una frase e' piu' lunga del suo spazio la accelera (atempo, senza cambiare il tono) fino a starci.
Modello: kokoro-v1.0.onnx e voices-v1.0.bin dalla release GitHub thewh1teagle/kokoro-onnx (model-files-v1.0).
Uso: BEAT=2.0 python3 voce_reel.py <script_reel.py> <cartella_modello> <out.wav> [voce] [velocita]
Poi: ffmpeg -i video.mp4 -i out.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest video_voce.mp4"""
import sys, os, subprocess, tempfile, importlib.util, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

script, mdir, out = sys.argv[1], sys.argv[2], sys.argv[3]
voice = sys.argv[4] if len(sys.argv) > 4 else "if_sara"
speed = float(sys.argv[5]) if len(sys.argv) > 5 else 1.25
spec = importlib.util.spec_from_file_location("reel", script); r = importlib.util.module_from_spec(spec)
argv = sys.argv; sys.argv = ["x"]; spec.loader.exec_module(r); sys.argv = argv
spoken = getattr(r, "SPOKEN", {})
k = Kokoro(os.path.join(mdir, "kokoro-v1.0.onnx"), os.path.join(mdir, "voices-v1.0.bin"))
SR = 24000
track = np.zeros(int((r.DUR + 0.5) * SR), dtype=np.float32)
for a, b, s in r.SUBS:
    txt = spoken.get(s, s).replace("…", "")
    au, sr = k.create(txt, voice=voice, speed=speed, lang="it"); assert sr == SR
    idx = np.where(np.abs(au) > 0.01)[0]; au = au[max(0, idx[0] - 120): idx[-1] + 1200].astype(np.float32)
    room = (b - a) - 0.12
    if len(au) / SR > room:
        f = len(au) / SR / room
        with tempfile.TemporaryDirectory() as d:
            sf.write(d + "/i.wav", au, SR)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", d + "/i.wav", "-filter:a", f"atempo={f:.4f}", d + "/o.wav"], check=True)
            au, _ = sf.read(d + "/o.wav", dtype="float32")
        print(f"accelerata x{f:.2f}: {s}")
    i0 = int((a + 0.06) * SR); track[i0:i0 + len(au)] += au[: len(track) - i0]
track = track / max(1e-6, np.abs(track).max()) * 0.89
st = np.stack([track, track], axis=1)
sf.write(out, st, SR)
print("voce:", out, round(len(track) / SR, 2), "s")
