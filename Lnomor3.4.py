from pathlib import Path

path = Path("guest_book.txt")
names = ""

while True:
    try:
        # Meminta input angka
        angka1 = int(input("Masukkan angka pertama (atau ketik 'e' untuk keluar): "))
        angka2 = int(input("Masukkan angka kedua: "))

        hasil = angka1 + angka2
        print("Hasil penjumlahan:", hasil)

        # Simpan hasil ke file
        names += f"{angka1} + {angka2} = {hasil}\n"

    except ValueError:
        # Jika input bukan angka, tampilkan pesan dan ulangi
        print("Input tidak valid. Harap masukkan angka saja.")
        continue

    keluar = input("Ketik 'e' untuk keluar, atau tekan Enter untuk lanjut: ")
    if keluar == "e":
        break

path.write_text(names)
print("Semua hasil sudah disimpan di guest_book.txt")