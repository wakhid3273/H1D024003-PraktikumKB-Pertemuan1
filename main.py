"""
main.py
Titik masuk utama program Mesin Cerita Otomatis.
Hanya berisi alur menu — logika ada di modul masing-masing.

Jalankan dengan:
    python main.py
"""

from data import GENRE_TERSEDIA
from generator import buat_cerita
from display import (
    tampilkan_header,
    tampilkan_menu,
    tampilkan_cerita,
    tampilkan_pesan_keluar,
)
from statistik import tampilkan_statistik


def main() -> None:
    riwayat_cerita: list = []   # menyimpan semua cerita sesi ini

    tampilkan_header()

    # while loop: program berjalan sampai user memilih keluar
    while True:
        tampilkan_menu()
        pilihan = input("\n  Pilihan kamu (1/2/3): ").strip()

        if pilihan == "1":
            print(f"\n  Genre tersedia: {', '.join(GENRE_TERSEDIA)}")

            genre_input = input(
                "  Pilih genre (Enter untuk acak): "
            ).strip().lower()

            # Jika kosong → acak
            if genre_input == "":
                genre_input = "acak"

            # Jika tidak ada di daftar → acak
            if genre_input not in GENRE_TERSEDIA:
                print("  Genre tidak dikenal. Menggunakan genre acak.\n")
                genre_input = "acak"

            data = buat_cerita(genre_input)

            tampilkan_cerita(data)

            riwayat_cerita.append(data)

        elif pilihan == "2":
            tampilkan_statistik(riwayat_cerita)

        elif pilihan == "3":
            tampilkan_pesan_keluar()
            break

        else:
            print("\n  Pilihan tidak valid, coba lagi.\n")


if __name__ == "__main__":
    main()