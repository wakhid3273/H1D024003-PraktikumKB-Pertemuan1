"""
generator.py
Logika pembuatan cerita. Semua elemen diambil dari pool
genre yang sama agar cerita konsisten.
Library: random, textwrap
"""

import random
import textwrap

from data import DATA_GENRE, TEMPLATE_CERITA, GENRE_TERSEDIA


def ambil_pool(genre: str) -> dict:
    """Ambil pool data sesuai genre. Jika acak, gabungkan semua."""
    if genre != "acak":
        return DATA_GENRE[genre]

    pool: dict = {k: [] for k in ["karakter", "lokasi", "konflik", "twist", "ending"]}
    for data in DATA_GENRE.values():
        for kunci in pool:
            pool[kunci].extend(data[kunci])
    return pool


def buat_cerita(genre: str = "acak") -> dict:
    """Buat cerita dengan semua elemen dari genre yang sama."""
    pool     = ambil_pool(genre)
    karakter = random.choice(pool["karakter"])
    lokasi   = random.choice(pool["lokasi"])
    konflik  = random.choice(pool["konflik"])
    twist    = random.choice(pool["twist"])
    ending   = random.choice(pool["ending"])
    template = random.choice(TEMPLATE_CERITA)

    teks = template.format(
        nama=karakter[0],
        deskripsi=karakter[1],
        lokasi=lokasi,
        konflik=konflik,
        twist=twist,
        ending=ending,
    )

    return {
        "genre"    : genre,
        "karakter" : karakter[0],
        "lokasi"   : lokasi,
        "konflik"  : konflik,
        "cerita"   : textwrap.fill(teks, width=65),
    }