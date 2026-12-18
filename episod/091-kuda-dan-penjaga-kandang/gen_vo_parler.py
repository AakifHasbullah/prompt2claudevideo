#!/usr/bin/env python3
"""
Jana suara narator Bahasa Melayu untuk episod 091 guna model TTS Malaysia
(mesolitica/malaysian-parler-tts-tiny-v1, dari Hugging Face).

Hasil: assets/vo/<kunci>.wav untuk setiap segmen dalam SEGS (build_audio.py).
Lepas itu jalankan build_audio.py seperti biasa. Ia akan guna fail vo ini.

Keperluan (Python 3.11, di venv berasingan):
    pip install -c constraints.txt torch==2.5.1 torchaudio==2.5.1 transformers==4.46.1 soundfile parler-tts
    constraints.txt: torch==2.5.1 / torchaudio==2.5.1 / transformers==4.46.1

Guna: <python-venv> gen_vo_parler.py [kunci ...]   (contoh: gen_vo_parler.py s1 s2)
Pada CPU, satu segmen ambil kira-kira 20 hingga 40 saat.
"""
import sys
import time
from pathlib import Path

import soundfile as sf
import torch
from parler_tts import ParlerTTSForConditionalGeneration
from transformers import AutoTokenizer

from build_audio import SEGS, VO

MODEL = "mesolitica/malaysian-parler-tts-tiny-v1"
# Label penutur yang disokong model. Pilih label yang tidak sama dengan nama tokoh sebenar.
SPEAKER = "KP"


def main():
    only = set(sys.argv[1:])
    VO.mkdir(parents=True, exist_ok=True)
    device = "cuda:0" if torch.cuda.is_available() else "cpu"

    t0 = time.time()
    model = ParlerTTSForConditionalGeneration.from_pretrained(MODEL).to(device).eval()
    tok = AutoTokenizer.from_pretrained(MODEL)
    sr = model.config.sampling_rate
    print(f"model dimuatkan dalam {time.time() - t0:.0f}s, device={device}, sr={sr}", flush=True)

    desc = tok(SPEAKER, return_tensors="pt").to(device)
    for key, text in SEGS:
        if only and key not in only:
            continue
        out = VO / f"{key}.wav"
        t1 = time.time()
        pids = tok(text, return_tensors="pt").to(device)
        with torch.no_grad():
            gen = model.generate(
                input_ids=desc.input_ids,
                attention_mask=desc.attention_mask,
                prompt_input_ids=pids.input_ids,
                prompt_attention_mask=pids.attention_mask,
            )
        audio = gen.cpu().numpy().squeeze()
        sf.write(str(out), audio, sr, subtype="PCM_16")
        print(f"{key}: {len(audio) / sr:.1f}s audio, dijana dalam {time.time() - t1:.0f}s -> {out.name}", flush=True)


if __name__ == "__main__":
    main()
