from pathlib import Path

file_path = Path("guest_book.txt")
names = ""

while True:
    name = input("Masukkan nama (atau ketik 'e' untuk keluar): ")
    if name == "e":
        break
    names += name + "\n"

file_path.write_text(names)
print("Semua nama sudah disimpan di guest_book.txt")