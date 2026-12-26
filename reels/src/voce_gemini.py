"""Voce dei Reel con Google Gemini TTS (piano gratuito, scelto da Gianni il 13/12/2026 al posto di Kokoro).
Stesso uso e stesso timeline.json di voce_reel.py, quindi lo script del Reel non cambia:
  python3 voce_gemini.py <script_reel.py> <out_dir> [voce] [modello]
  -> out_dir/voce.wav e out_dir/timeline.json; poi VOCE=out_dir/timeline.json python3 <script_reel.py> video.mp4
Chiave: variabile d'ambiente GEMINI_API_KEY dell'ambiente cloud "zenit-media" (il segreto di rete non va: il modulo
non permette l'header x-goog-api-key senza prefisso). Mai nel repo.
Tutto il Reel si genera con UNA richiesta (limite gratuito: 10 richieste al giorno per modello) e si taglia\nsulle pause in una clip per frase (cache in out_dir/frasi/); su 429 aspetta e riprova.
Il testo letto e' SPOKEN[sottotitolo] se c'e', altrimenti il sottotitolo."""
import sys, os, json, time, base64, hashlib, urllib.request, urllib.error
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voce_reel import load, MIN_SUB, SCENE_TAIL, MIN_SCENE
SCENE_TAIL = float(os.environ.get("CODA_SCENA", SCENE_TAIL))   # coda muta a fine scena; piu' corta = Reel piu' svelto, voce uguale (Regista 26/12)
PAUSE = 0.08           # le clip di Gemini hanno gia' il loro respiro: pausa piu' corta che con Kokoro

SR = 24000
# Le note di regia vanno separate dalla trascrizione: senza i titoli il modello legge ad alta voce anche le istruzioni.
STYLE = ("## NOTE DI REGIA (non leggere)\nVoce femminile italiana, calda e sorridente, naturale, come un'amica "
         "che spiega una cosa utile in un Reel Instagram. Ritmo svelto e scorrevole da Reel, pause brevissime tra le frasi, senza strascicare.\n\n"
         "## TRASCRIZIONE (leggi solo questo)\n")


def synth(text, voice, model, cache, trim=True):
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
            msg = e.read()
            if e.code == 429 and b"per day" in msg:
                raise SystemExit(f"Gemini TTS: finite le richieste gratuite di oggi per {model}. Riprova domani o usa un altro modello.")
            if e.code in (429, 500, 503) and attempt < 5:
                time.sleep(25 * (attempt + 1)); continue
            raise SystemExit(f"Gemini TTS {e.code}: {msg[:400]!r}")
    b64 = r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"]
    au = np.frombuffer(base64.b64decode(b64), dtype="<i2").astype(np.float32) / 32768.0
    if trim:
        idx = np.where(np.abs(au) > 0.01)[0]             # taglia i silenzi in testa e in coda
        au = au[max(0, idx[0] - 240): idx[-1] + 2400]
    np.save(path, au); return au


def anchors(au, texts, model=os.environ.get("MODELLO_ANCORE", "gemini-flash-latest")):  # se 503: MODELLO_ANCORE=gemini-flash-lite-latest
    """Secondi di inizio di ogni frase nell'audio, chiesti a un modello Gemini che ascolta (stima, +-0,5 s)."""
    import io
    buf = io.BytesIO(); sf.write(buf, au, SR, format="WAV"); b64 = base64.b64encode(buf.getvalue()).decode()
    righe = "\n".join(f"{i + 1}. {t}" for i, t in enumerate(texts))
    body = {"contents": [{"parts": [{"inlineData": {"mimeType": "audio/wav", "data": b64}},
            {"text": "L'audio legge queste frasi in ordine:\n" + righe + "\nPer ogni frase dimmi il secondo esatto "
             "in cui inizia. Rispondi solo con una lista JSON di numeri (secondi, con decimali)."}]}],
            "generationConfig": {"responseMimeType": "application/json"}}
    hdr = {"Content-Type": "application/json"}
    if os.environ.get("GEMINI_API_KEY"): hdr["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
    req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                 json.dumps(body).encode(), hdr)
    r = json.load(urllib.request.urlopen(req, timeout=180))
    out = json.loads(r["candidates"][0]["content"]["parts"][-1]["text"])
    assert len(out) == len(texts), out
    return [float(x) for x in out]


def synth_all(texts, voice, model, cache):
    """UNA sola richiesta per tutto il Reel (il piano gratuito concede ~10 richieste al giorno per modello),
    poi taglio l'audio in una clip per frase sulle pause, scegliendo i tagli vicini a dove li aspetto
    in base alla lunghezza del testo (programmazione dinamica)."""
    au = synth("\n".join(texts), voice, model, cache, trim=False)
    hop = 240                                            # 10 ms
    en = np.array([np.abs(au[i:i + hop]).max() for i in range(0, len(au) - hop, hop)])
    # accorcio le pause lunghe (oltre 0,3 s) a 0,3 s: la voce resta alla sua velocita', spariscono solo i vuoti
    keep = np.ones(len(en), bool); i = 0
    while i < len(en):
        if en[i] <= 0.02:
            j = i
            while j < len(en) and en[j] <= 0.02: j += 1
            m = int(round(float(os.environ.get("PAUSA_MAX", "0.3")) * 50))   # meta' pausa in frame; 0.2 = Reel piu' svelto, voce uguale
            if j - i > 2 * m: keep[i + m: j - m] = False
            i = j
        else: i += 1
    au = np.concatenate([au[k * hop:(k + 1) * hop] for k in np.where(keep)[0]]); en = en[keep]
    on = en > 0.02
    first, last = np.argmax(on), len(on) - 1 - np.argmax(on[::-1])
    gaps = []; i = first                                 # pause: (inizio, fine) in frame
    while i < last:
        if not on[i]:
            j = i
            while j < last and not on[j]: j += 1
            if j - i >= 8: gaps.append((i, j))
            i = j
        else: i += 1
    n = len(texts); chars = np.cumsum([len(t) + 6 for t in texts]); chars = chars / chars[-1]
    exp = first + chars[:-1] * (last - first)            # dove mi aspetto i tagli (in base al testo)
    if os.environ.get("ANCORE"):                        # ancore a mano (secondi sull'audio con le pause accorciate):
        exp = np.array([float(x) for x in os.environ["ANCORE"].split(",")]) * 100   # nessuna richiesta in piu' (Regista 21/12)
    else:
        try: exp = np.array(anchors(au, texts)[1:]) * 100   # meglio: chiedo a Gemini dove inizia ogni frase
        except Exception as e: print("ancore non disponibili, uso la lunghezza del testo:", e)
    if os.environ.get("PAUSE_DEBUG"):
        print("pause (s):", [(round(a / 100, 2), round(b / 100, 2)) for a, b in gaps])
    G = len(gaps); INF = 1e18
    cost = lambda k, g: ((gaps[g][0] + gaps[g][1]) / 2 - exp[k]) ** 2 / 50 ** 2 - (gaps[g][1] - gaps[g][0]) / 15
    D = np.full((n - 1, G), INF); P = np.zeros((n - 1, G), int)
    for g in range(G): D[0, g] = cost(0, g)
    for k in range(1, n - 1):
        for g in range(k, G):
            h = int(np.argmin(D[k - 1, :g])); D[k, g] = D[k - 1, h] + cost(k, g); P[k, g] = h
    g = int(np.argmin(D[-1])); cuts = []
    for k in range(n - 2, -1, -1): cuts.append(gaps[g]); g = P[k, g]
    cuts = cuts[::-1]
    bounds = [first * hop] + [x for a, b in cuts for x in (a * hop, b * hop)] + [(last + 1) * hop]
    clips = []
    for k in range(n):
        a, b = bounds[2 * k], bounds[2 * k + 1]
        clips.append(au[max(0, a - 240): min(len(au), b + 1200)])
    return clips


if __name__ == "__main__":
    script, out = sys.argv[1], sys.argv[2]
    voice = sys.argv[3] if len(sys.argv) > 3 else os.environ.get("VOCE_GEMINI", "Kore")
    model = sys.argv[4] if len(sys.argv) > 4 else os.environ.get("MODELLO_TTS", "gemini-3.8-flash-tts")
    cache = os.path.join(out, "frasi"); os.makedirs(cache, exist_ok=True)
    r = load(script); spoken = getattr(r, "SPOKEN", {})
    MIN_SCENE = {**MIN_SCENE, **getattr(r, "MIN_SCENE", {})}   # lo script puo' allungare una scena (es. pausa dopo una domanda)
    nsc = len(r.SC) - 1
    by_scene = [[s for a, b, s in r.SUBS if r.SC[i] <= a < r.SC[i + 1]] for i in range(nsc)]
    t = 0.0; scenes = [0.0]; subs = []; b1 = []; b2 = []; clips = []; log = []
    texts = [spoken.get(s, s).replace("…", "") for lines in by_scene for s in lines]
    allclips = iter(synth_all(texts, voice, model, cache))
    for i, lines in enumerate(by_scene):
        st = t; starts = []
        for s in lines:
            au = next(allclips); n = len(au) / SR
            starts.append(t); clips.append((t + 0.08, au)); log.append((s, round(n, 2)))
            t += max(MIN_SUB + 0.005, n + PAUSE)   # +0,005: arrotondando non scende sotto 1,5 s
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
