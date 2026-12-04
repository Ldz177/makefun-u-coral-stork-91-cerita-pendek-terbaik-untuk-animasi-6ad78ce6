#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one short story (max 1000 characters, Indonesian) to /output/entry.txt.
No external dependencies, no network.
"""

import os
import sys

STORY = (
    "Setiap Jumat pukul sembilan pagi, lelaki itu datang. Tiga puluh empat tahun, "
    "kemeja biru yang sama, kunci yang sama: kunci rumah bercat kuning, giginya sudah aus. "
    "Pak Darno, enam puluh tiga tahun, tukang duplikat kunci di Pasar Senen, "
    "memotong kuningan itu tanpa bertanya. Mesin gerinda memercikkan bunga api. "
    "Sebelas Jumat, sebelas kunci. "
    "Jumat kedua belas, Darno bertanya, \"Buat apa sebanyak ini, Mas?\" "
    "Lelaki itu tersenyum. \"Ibu saya tujuh puluh delapan tahun. Ia sering terkunci "
    "di luar, lalu lupa jalan pulang. Setiap kunci ini saya titipkan ke tetangga "
    "\u2014 sebelas rumah di gang kami.\" Ia mengeluarkan kunci kedua belas, meletakkannya di meja. "
    "\"Yang ini untuk Bapak.\" Darno terdiam. Tangan keriputnya menggenggam kunci itu. "
    "\"Biar kalau Ibu nyasar sampai ke pasar ini,\" kata lelaki itu, \"ada yang membukakan pintu.\" "
    "Jumat berikutnya, Darno memasang gantungan baru di dinding toko: dua belas kunci, dua belas nama. "
    "Di bawahnya, sepucuk surat kecil: Terima kasih sudah menjaga Ibu."
)


def main() -> None:
    story = STORY
    if not story or not story.strip():
        print("ERROR: story is empty or only whitespace", file=sys.stderr)
        sys.exit(1)
    if len(story) > 1000:
        print(f"ERROR: story is {len(story)} characters, over the 1000 limit", file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(story)
    print(f"Wrote /output/entry.txt ({len(story)} characters)")


if __name__ == "__main__":
    main()
