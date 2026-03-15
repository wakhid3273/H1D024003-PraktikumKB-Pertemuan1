"""
display.py
Berisi semua fungsi untuk menampilkan output ke layar.
Dipisah agar logika tampilan tidak bercampur dengan logika program.
"""

LEBAR = 65


def garis(karakter: str = "─") -> str:
    return karakter * LEBAR


def tampilkan_header() -> None:
    """Tampilkan header saat program pertama dijalankan."""
    print("\n" + garis("═"))
    print("        PROGRAM CERITA OTOMATIS  —  Story Generator")
    print("        Struktur Data · Struktur Kontrol · Library")
    print(garis("═"))


def tampilkan_menu() -> None:
    """Tampilkan pilihan menu utama."""
    print("  [1] Buat cerita baru")
    print("  [2] Lihat statistik sesi")
    print("  [3] Keluar")


def tampilkan_cerita(data: dict) -> None:
    """Tampilkan satu cerita yang sudah dibuat."""
    print(f"\n{garis()}")
    print(f"  GENRE    : {data['genre'].upper()}")
    print(f"  KARAKTER : {data['karakter']}")
    print(garis())
    print()
    print(data["cerita"])
    print(f"\n{garis()}\n")


def tampilkan_pesan_keluar() -> None:
    """Tampilkan pesan perpisahan."""
    print("\n  Sampai jumpa, penulis! Semoga inspirasimu terus mengalir.\n")