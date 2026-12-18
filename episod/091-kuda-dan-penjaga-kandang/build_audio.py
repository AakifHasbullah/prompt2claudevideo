#!/usr/bin/env python3
"""
Bina narasi + timing untuk episod 091 (Kuda dan Penjaga Kandang).

Cara kerja:
- Untuk setiap segmen, kalau ada assets/vo/<kunci>.wav, fail itu dipakai (rakaman sendiri).
- Kalau tiada, teks disintesis guna espeak-ng (suara Melayu, robotik, untuk draf sahaja).
- Hasil: assets/narration.wav, assets/words.js (timing perkataan), assets/timing.js (scene + ayat).

Timing perkataan dibahagi ikut panjang huruf dalam setiap segmen. Ini anggaran, bukan
penjajaran sebenar. Untuk caption yang tepat, guna forced aligner pada rakaman sebenar.

Guna:  python3 build_audio.py
"""
import json
import re
import subprocess
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
VO = ASSETS / "vo"
SR = 22050
PAD_IN = 0.5    # senyap sebelum suara
PAD_OUT = 0.9   # senyap selepas suara
END_PAD = 1.0   # senyap di hujung video

# (kunci scene, teks narasi). Setiap scene ada dua ayat, kecuali intro dan end.
SEGS = [
    ("intro", "Kuda dan Penjaga Kandang."),
    ("s1", "Di sebuah ladang, tinggal seekor kuda yang sangat gagah. "
           "Tuannya menjaga kuda itu dengan baik, kerana kuda itu sering membantu membawa barang."),
    ("s2", "Seorang penjaga kandang ditugaskan memberi makan dan membersihkan kuda tersebut. "
           "Tetapi dia lebih suka berbual dan berehat daripada melakukan tugasnya."),
    ("s3", "Dia hanya membersihkan kandang apabila tuannya datang memeriksa. "
           "Kuda itu pula terpaksa tinggal di tempat yang kurang bersih dan sering menunggu makanan."),
    ("s4", "Suatu hari, tuan ladang menyedari keadaan kandang yang tidak terurus. "
           "Dia memanggil penjaga itu dan bertanya mengapa tugasnya tidak dibuat dengan baik."),
    ("s5", "Penjaga itu berjanji akan berubah. "
           "Mulai hari itu, dia membersihkan kandang setiap pagi dan menyediakan makanan tepat pada waktunya."),
    ("s6", "Kuda itu kembali sihat dan bertenaga. "
           "Tuan ladang pun gembira kerana amanahnya dilaksanakan dengan baik."),
    ("end", "Laksanakan tanggungjawab dengan bersungguh-sungguh walaupun tiada orang yang memerhatikan. "
            "Sikap berdisiplin dan amanah menjadikan kita lebih dipercayai."),
]


def to_norm_wav(src: Path, dst: Path) -> Path:
    """Tukar mana-mana WAV kepada 22050 Hz mono 16-bit supaya senang digabung."""
    subprocess.run(
        ["ffmpeg", "-y", "-loglevel", "error", "-i", str(src),
         "-ar", str(SR), "-ac", "1", "-sample_fmt", "s16", str(dst)],
        check=True,
    )
    return dst


def speech_for(key: str, text: str) -> Path:
    override = VO / f"{key}.wav"
    if override.exists():
        return to_norm_wav(override, VO / f"{key}.norm.wav")
    raw = VO / f"{key}.espeak.wav"
    subprocess.run(["espeak-ng", "-v", "ms", "-s", "140", "-w", str(raw), text], check=True)
    return to_norm_wav(raw, VO / f"{key}.norm.wav")


def read_frames(p: Path) -> bytes:
    with wave.open(str(p)) as w:
        return w.readframes(w.getnframes())


def silence(seconds: float) -> bytes:
    return b"\x00\x00" * int(SR * seconds)


def split_sentences(text: str):
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]


def main():
    VO.mkdir(parents=True, exist_ok=True)
    pcm = bytearray()
    words, scenes, sents = [], [], {}
    cursor = 0.0  # masa semasa dalam saat

    for idx, (key, text) in enumerate(SEGS):
        wav = speech_for(key, text)
        with wave.open(str(wav)) as w:
            dur = w.getnframes() / w.getframerate()

        seg_start = cursor
        speech_start = seg_start + PAD_IN
        pcm += silence(PAD_IN) + read_frames(wav) + silence(PAD_OUT)

        # taburkan masa perkataan ikut panjang huruf (anggaran)
        toks = text.split()
        weights = [max(1, len(re.sub(r"[^\w]", "", t))) + 1 for t in toks]
        total_w = sum(weights)
        t = speech_start
        word_times = []
        for tok, wgt in zip(toks, weights):
            d = dur * wgt / total_w
            word_times.append((tok, t, t + d))
            t += d
        for tok, s, e in word_times:
            words.append({"w": tok, "s": round(s, 3), "e": round(e, 3)})

        # masa setiap ayat = masa perkataan pertama dalam ayat itu
        sent_starts = []
        pos = 0
        for sent in split_sentences(text):
            n = len(sent.split())
            sent_starts.append(round(word_times[pos][1], 3))
            pos += n
        sents[key] = sent_starts

        cursor = speech_start + dur + PAD_OUT
        scenes.append({"k": key, "s": round(seg_start, 3)})

    total = round(cursor + END_PAD, 3)
    pcm += silence(END_PAD)

    # tamatkan setiap scene bila scene seterusnya bermula
    for i, sc in enumerate(scenes):
        sc["e"] = scenes[i + 1]["s"] if i + 1 < len(scenes) else total

    out_wav = ASSETS / "narration.wav"
    with wave.open(str(out_wav), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(bytes(pcm))

    (ASSETS / "words.js").write_text(
        "const WORDS=" + json.dumps(words, ensure_ascii=False) + ";\n", encoding="utf-8")
    (ASSETS / "timing.js").write_text(
        "const SCENES=" + json.dumps(scenes) + ";\n"
        "const SENTS=" + json.dumps(sents) + ";\n"
        "const TOTAL=" + json.dumps(total) + ";\n", encoding="utf-8")
    print(f"siap: {out_wav.name}, jumlah {total:.2f} saat, {len(words)} perkataan")


if __name__ == "__main__":
    main()
