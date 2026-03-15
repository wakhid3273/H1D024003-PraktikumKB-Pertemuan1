LEBAR = 65


def hitung_frekuensi(riwayat: list, kunci: str) -> dict:
    frekuensi: dict = {}

    for item in riwayat:
        nilai = item[kunci]
        frekuensi[nilai] = frekuensi.get(nilai, 0) + 1

    return frekuensi


def tampilkan_statistik(riwayat: list) -> None:
    garis = "─" * LEBAR

    if not riwayat:
        print(f"\n{garis}")
        print("  Belum ada cerita yang dibuat.")
        print(f"{garis}\n")
        return

    frek_genre     = hitung_frekuensi(riwayat, "genre")
    frek_karakter  = hitung_frekuensi(riwayat, "karakter")

    print(f"\n{garis}")
    print("  STATISTIK SESI INI")
    print(garis)
    print(f"  Total cerita dibuat : {len(riwayat)}")

    print()
    print("  Genre terpopuler:")
    
    for genre, jumlah in sorted(frek_genre.items(), key=lambda x: -x[1]):
        print(f"    • {genre:<10} → {jumlah}x")

    print()
    print("  Karakter yang muncul:")
    for karakter, jumlah in sorted(frek_karakter.items(), key=lambda x: -x[1]):
        print(f"    • {karakter:<10} → {jumlah}x")

    print(f"{garis}\n")