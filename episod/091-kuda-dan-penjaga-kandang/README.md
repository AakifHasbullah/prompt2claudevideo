# 091 · Kuda dan Penjaga Kandang

Video 9:16 (1080 x 1920), kira-kira 95 saat. Nilai murni: disiplin, menjaga amanah, usaha yang bersungguh-sungguh.

Sumber cerita: The Horse and the Groom (rujuk `script.md` untuk teks narasi penuh).

## Struktur folder

```
091-kuda-dan-penjaga-kandang/
├── index.html          # scene, kad, caption, animasi (HTML + JS)
├── build_audio.py      # jana narasi + timing (perkataan, ayat, scene)
├── make_art.py         # jana ilustrasi vektor ringkas s1-s6
├── render.mjs          # render frame demi frame -> MP4 (Playwright + ffmpeg)
├── script.md           # teks narasi, storyboard, panduan ilustrasi
├── assets/
│   ├── narration.wav   # dijana oleh build_audio.py
│   ├── words.js        # dijana: timing setiap perkataan (untuk caption)
│   ├── timing.js       # dijana: masa scene dan ayat
│   ├── vo/             # letak rakaman sendiri di sini (lihat bawah)
│   └── art/            # ilustrasi s1.svg hingga s6.svg (dijana oleh make_art.py)
└── out/                # output render (tidak di-commit, ada dalam .gitignore)
```

## Cara guna

Keperluan: Python 3, ffmpeg, espeak-ng (untuk suara draf), Node.js dengan Playwright (global).

```bash
cd episod/091-kuda-dan-penjaga-kandang

# 1. Jana narasi dan timing
python3 build_audio.py

# 2. Semak visual pada beberapa masa (PNG dalam out/preview)
node render.mjs --preview 2,25,50,85

# 3. Render video penuh (output: out/091-kuda-dan-penjaga-kandang.mp4)
node render.mjs
```

## Ganti suara dengan rakaman sendiri

Rakam setiap segmen sebagai fail berasingan dalam `assets/vo/`, guna nama kunci ini:
`intro.wav`, `s1.wav`, `s2.wav`, `s3.wav`, `s4.wav`, `s5.wav`, `s6.wav`, `end.wav`.

Lepas itu jalankan `python3 build_audio.py` semula. Script akan guna rakaman itu dan jana semula timing. Jika fail tiada, espeak-ng digunakan.

Timing perkataan dianggarkan ikut panjang huruf, jadi caption mungkin tersasar sedikit. Untuk caption yang tepat, guna forced aligner (contoh: Montreal Forced Aligner) pada rakaman sendiri, kemudian tulis semula `assets/words.js`. Ini belum dibuat dalam episod ini.

## Ganti ilustrasi

Ilustrasi ada dalam `assets/art/` sebagai `s1.svg` hingga `s6.svg`, dijana oleh `make_art.py` (vektor ringkas). Ganti dengan fail sendiri menggunakan nama yang sama (PNG atau SVG, tukar `src` dalam `index.html` jika perlu, disarankan 880 x 620 px).

## Guna untuk episod lain (template)

1. Salin folder ini, tukar nama kepada `NNN-nama-cerita`.
2. Tukar `SEGS` dalam `build_audio.py`: kunci dan teks narasi. Kekalkan 2 ayat setiap scene supaya kad 1 dan kad 2 sepadan.
3. Tukar kad, label chip dan teks placeholder dalam `index.html` ikut cerita baru.
4. Ganti `assets/art/` dan `assets/vo/`.
5. Jalankan `build_audio.py`, `render.mjs --preview`, kemudian render penuh.

Scene dan kad dalam `index.html` masih ditulis tangan untuk setiap episod. Ini perkara pertama yang aku akan automatikkan kalau nak 100 episod.
