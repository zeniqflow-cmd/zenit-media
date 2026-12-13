"""Voce dei Reel con Google Gemini TTS (piano gratuito, scelto da Gianni il 13/12/2026 al posto di Kokoro).
Stesso uso e stesso timeline.json di voce_reel.py, quindi lo script del Reel non cambia:
  python3 voce_gemini.py <script_reel.py> <out_dir> [voce] [modello]
  -> out_dir/voce.wav e out_dir/timeline.json; poi VOCE=out_dir/timeline.json python3 <script_reel.py> video.mp4
Chiave: header x-goog-api-key aggiunto dal proxy (segreto di rete dell'ambiente "zenit-media" sull'host
generativelanguage.googleapis.com) oppure variabile GEMINI_API_KEY. Mai nel repo.
Ogni frase si genera a parte (cache in out_dir/frasi/) per sapere quando inizia; su 429 aspetta e riprova.
Il testo letto e' SPOKEN[sottotitolo] se c'e', altrimenti il sottotitolo."""
import sys, os, json, time, base64, hashlib, urllib.request, urllib.error
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voce_reel import load, MIN_SUB, PAUSE, SCENE_TAIL, MIN_SCENE

SR = 24000
STYLE = ("Leggi in italiano, con tono caldo, sicuro e amichevole, ritmo naturale da video social, "
         "come un'amica che spiega una cosa utile. Testo: ")


def synth(text, voice, model, cache):
    key = hashlib.sha1(f"{model}|{voice}|{text}".encode()).hexdigest()[:16]
    path = os.path.join(cache, key + ".npy")
    if os.path.exists(path): return np.load(path)
    body = {"contents": [{"parts": [{"text": STYLE + text}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    hdr = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"): hdr["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    for attempt in range(6):
        try:
            req = urllib.request.Request(url, json.dumps(body).encode(), hdr)
            r = json.load(urllib.request.urlopen(req, timeout=120)); break
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 503) and attempt < 5:
                time.sleep(25 * (attempt + 1)); continue
            raise SystemExit(f"Gemini TTS {e.code}: {e.read()[:400]!r}")
    b64 = r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
    au = np.frombuffer(base64.b64decode(b64), dtype="<i2").astype(np.float32) / 32768.0
    idx = np.where(np.abs(au) > 0.01)[0]                 # taglia i silenzi in testa e in coda
    au = au[max(0, idx[0] - 240): idx[-1] + 2400]
    np.save(path, au); return au


if __name__ == "__main__":
    script, out = sys.argv[1], sys.argv[2]
    voice = sys.argv[3] if len(sys.argv) > 3 else os.environ.get("VOCE_GEMINI", "Kore")
    model = sys.argv[4] if len(sys.argv) > 4 else os.environ.get("MODELLO_TTS", "gemini-2.5-flash-preview-tts")
    cache = os.path.join(out, "frasi"); os.makedirs(cache, exist_ok=True)
    r = load(script); spoken = getattr(r, "SPOKEN", {})
    nsc = len(r.SC) - 1
    by_scene = [[s for a, b, s in r.SUBS if r.SC[i] <= a < r.SC[i + 1]] for i in range(nsc)]
    t = 0.0; scenes = [0.0]; subs = []; b1 = []; b2 = []; clips = []; log = []
    for i, lines in enumerate(by_scene):
        st = t; starts = []
        for s in lines:
            au = synth(spoken.get(s, s).replace("…", ""), voice, model, cache); n = len(au) / SR
            starts.append(t); clips.append((t + 0.08, au)); log.append((s, round(n, 2)))
            t += max(MIN_SUB, n + PAUSE)
        end = max(t - PAUSE + SCENE_TAIL, st + MIN_SCENE.get(i, 0))
        t = end; scenes.append(round(end, 3))
        for j, s in enumerate(lines):
            subs.append([round(starts[j], 3), round(starts[j + 1] if j + 1 < len(lines) else end, 3), s])
        b1.append(round((starts[1] - st) if len(starts) > 1 else (end - st) / 2, 3))
        b2.append(round((starts[2] - st) if len(starts) > 2 else (end - st) * 0.75, 3))
    track = np.zeros(int((t + 0.3) * SR), dtype=np.float32)
    for t0, au in clips:
        i0 = int(t0 * SR); track[i0:i0 + len(au)] += au[: len(track) - i0]
    track = track / max(1e-6, np.abs(track).max()) * 0.89
    sf.write(os.path.join(out, "voce.wav"), np.stack([track, track], axis=1), SR)
    json.dump({"engine": "gemini", "voice": voice, "model": model, "scenes": scenes, "subs": subs, "b1": b1, "b2": b2,
               "frasi": log}, open(os.path.join(out, "timeline.json"), "w"), ensure_ascii=False, indent=1)
    for s, n in log: print(f"{n:4.2f}s  {s}")
    print("durata", round(scenes[-1], 2), "s")
