"""Satu Tangan Tanpa Cat — cerita pendek untuk animasi AI."""

import os
from pathlib import Path

TITLE = "Satu Tangan Tanpa Cat"

PARAGRAPHS = [
    (
        "Bimo dicat perak seluruh tubuh, berdiri di perempatan sejak "
        "subuh. Ia hanya bergerak patah-patah saat lampu merah; selebihnya "
        "ia patung, dan patung tidak perlu dikenal siapa pun. Koinnya ia "
        "simpan untuk cat perak baru."
    ),
    (
        "Nia, enam tahun, selalu menaruh koin lima ratus, "
        "lalu menempel stiker bintang emas di kaki Bimo. “Kalau bintangnya "
        "sampai lutut, Ayah pulang dari kapal,” katanya. Bintang itu naik "
        "sedikit demi sedikit."
    ),
    (
        "Sore hujan, Nia tidak datang. Lalu Bimo melihatnya di seberang: "
        "sandal merahnya hanyut di selokan, dan ia mengejarnya ke tengah "
        "jalan saat lampu hijau. Klakson meraung. Patung itu berlari. Hujan "
        "mengikis cat di wajahnya; stiker bintang lepas satu-satu, "
        "beterbangan seperti jejak emas. Bimo menggendong Nia, meraih "
        "sandal itu, menyeberang separuh manusia."
    ),
    (
        "Besoknya Bimo kembali perak, kecuali satu tangan yang ia biarkan "
        "tanpa cat. Nia menaruh koinnya di tangan itu, menggenggamnya erat, "
        "lalu menempel bintang terakhir di kulitnya yang hangat."
    ),
]


def story() -> str:
    return TITLE + "\n\n" + "\n\n".join(PARAGRAPHS) + "\n"


def main() -> None:
    text = story()
    assert 1 <= len(text.strip()) <= 1000, len(text.strip())
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
