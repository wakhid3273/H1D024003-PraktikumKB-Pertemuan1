LEBAR = 65


def garis(karakter: str = "─") -> str:
    return karakter * LEBAR


def tampilkan_header() -> None:
    print("\n" + garis("═"))
    print("        PROGRAM CERITA OTOMATIS  —  Story Generator")
    print("        Struktur Data · Struktur Kontrol · Library")
    print(garis("═"))


def tampilkan_menu() -> None:
    print("  [1] Buat cerita baru")
    print("  [2] Lihat statistik sesi")
    print("  [3] Keluar")


def tampilkan_cerita(data: dict) -> None:
    print(f"\n{garis()}")
    print(f"  GENRE    : {data['genre'].upper()}")
    print(f"  KARAKTER : {data['karakter']}")
    print(garis())
    print()
    print(data["cerita"])
    print(f"\n{garis()}\n")


def tampilkan_pesan_keluar() -> None:
    print("\n  Sampai jumpa, penikmat cerita.\n")