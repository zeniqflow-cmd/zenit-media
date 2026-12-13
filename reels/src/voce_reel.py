"""Voce italiana per i Reel omino: Kokoro-82M (Apache 2.0, vedi reels/LICENZE_VOCE.md), voce if_sara o im_nicola.
v2 (12/12/2026, dopo il parere di Gianni: "scattosa, accenti errati, non serve accelerare"):
- niente piu' accelerazione: la voce va alla sua velocita' e sono le scene ad allungarsi (timeline.json);
- fonemi corretti a mano: le "i" finali all'inglese (ɪ) diventano "i", le parole brevi (il, lo, che, a...)
  perdono l'accento che le faceva suonare a scatti, e gli accenti sbagliati di espeak si correggono in FIX.
Legge SUBS (e SPOKEN) dallo script del Reel: ogni scena e' l'insieme dei sottotitoli che cadono in quella scena.
Modello: kokoro-v1.0.onnx e voices-v1.0.bin dalla release GitHub thewh1teagle/kokoro-onnx (model-files-v1.0).
Uso: python3 voce_reel.py <script_reel.py> <cartella_modello> <out_dir> [voce] [velocita]
     -> out_dir/voce.wav e out_dir/timeline.json; poi VOCE=out_dir/timeline.json python3 <script_reel.py> video.mp4
     e ffmpeg -i video.mp4 -i out_dir/voce.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 160k -shortest video_voce.mp4"""
import sys, os, re, json, importlib.util, numpy as np, soundfile as sf

# parole che espeak accenta male (fonemi Kokoro/espeak, ˈ prima della vocale tonica)
FIX = {"dimenticalo": "dimˈentikalo", "automatico": "awtomˈatiko", "fuori": "fwˈɔri", "poi": "pˈɔj",
       "lei": "lˈɛj", "lui": "lˈuj", "zen": "dzˈɛn", "attenzione": "attentsjˈone",
       "desideri": "dezidˈɛri", "tuoi": "twˈɔj", "insieme": "insjˈɛme", "occhio": "ˈɔkkjo"}
# parole senza accento proprio: in italiano si appoggiano alla parola dopo
ATONE = {"il", "lo", "la", "i", "gli", "le", "un", "una", "a", "e", "o", "di", "da", "in", "su", "per",
         "con", "che", "se", "non", "ti", "mi", "ci", "si", "li", "ne", "dal", "dalla", "del", "della", "al", "alla", "ma"}
# (una lettera maiuscola da sola, es. "Scrivi A o B", resta accentata: e' il nome della lettera)
MIN_SUB = 1.5          # ogni sottotitolo resta a schermo almeno 1,5 s
PAUSE = 0.16           # respiro tra due frasi
SCENE_TAIL = 0.28      # coda di ogni scena dopo l'ultima frase
MIN_SCENE = {6: 2.2, 7: 3.0}   # il salto del risultato e la schermata finale da leggere


def phon(tok, text):
    out = []
    for tokw in text.split():
        m = re.match(r"^([«\"(]*)(.*?)([.,;:!?»\")…]*)$", tokw)
        pre, w, post = m.groups()
        lw = w.lower()
        if lw in FIX: p = FIX[lw]
        elif lw.startswith("dell'"): p = "dell" + tok.phonemize(lw[5:], "it").strip()
        else: p = tok.phonemize(w, "it").strip()
        if lw in ATONE and w not in ("A", "B", "C"): p = p.replace("ˈ", "").replace("ː", "")
        p = re.sub(r"ɪ\b", "i", p).replace("ɪ", "i").replace("ʊ", "u")
        out.append(p + post.replace("…", ""))
    return " ".join(out)


def load(script, env=None):
    old = os.environ.pop("VOCE", None)
    spec = importlib.util.spec_from_file_location("reel", script); r = importlib.util.module_from_spec(spec)
    argv = sys.argv; sys.argv = ["x"]; spec.loader.exec_module(r); sys.argv = argv
    if old: os.environ["VOCE"] = old
    return r


if __name__ == "__main__":
    script, mdir, out = sys.argv[1], sys.argv[2], sys.argv[3]
    voice = sys.argv[4] if len(sys.argv) > 4 else "if_sara"
    speed = float(sys.argv[5]) if len(sys.argv) > 5 else 1.1
    from kokoro_onnx import Kokoro   # import qui: voce_gemini.py usa load() senza Kokoro installato
    os.makedirs(out, exist_ok=True)
    r = load(script); spoken = getattr(r, "SPOKEN", {})
    k = Kokoro(os.path.join(mdir, "kokoro-v1.0.onnx"), os.path.join(mdir, "voices-v1.0.bin"))
    SR = 24000
    nsc = len(r.SC) - 1
    by_scene = [[s for a, b, s in r.SUBS if r.SC[i] <= a < r.SC[i + 1]] for i in range(nsc)]
    t = 0.0; scenes = [0.0]; subs = []; b1 = []; b2 = []; clips = []; log = []
    for i, lines in enumerate(by_scene):
        st = t; starts = []
        for s in lines:
            txt = spoken.get(s, s).replace("…", "")
            ph = phon(k.tokenizer, txt)
            au, sr = k.create(ph, voice=voice, speed=speed, lang="it", is_phonemes=True); assert sr == SR
            idx = np.where(np.abs(au) > 0.008)[0]; au = au[max(0, idx[0] - 240): idx[-1] + 2400].astype(np.float32)
            n = len(au) / SR
            starts.append(t); clips.append((t + 0.08, au)); log.append((s, ph, round(n, 2)))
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
    json.dump({"voice": voice, "speed": speed, "scenes": scenes, "subs": subs, "b1": b1, "b2": b2,
               "phonemes": log}, open(os.path.join(out, "timeline.json"), "w"), ensure_ascii=False, indent=1)
    for s, ph, n in log: print(f"{n:4.2f}s  {ph}")
    print("durata", round(scenes[-1], 2), "s")
