from pathlib import Path

# Meminta input nama
nama = input("Masukkan nama Anda (): ")

# Tentukan path file
file_path = Path("guest.txt")

# Tulis nama ke file
file_path.write_text(nama)

print("Nama Anda telah disimpan di guest.txt")