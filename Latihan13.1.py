# Kelas Internet
class Internet:
    def ambil_library(self, nama_lib):
        print(f"Mengunduh library {nama_lib}...")


# Kelas Laptop
class Laptop:
    def __init__(self):
        self.jaringan = Internet()

    def compile_code(self):
        print("Kode berhasil dikompilasi.")

    def ambil_library(self, lib):
        self.jaringan.ambil_library(lib)


# Kelas Mahasiswi
class Mahasiswi:
    def __init__(self, nama):
        self.nama = nama
        self.laptop = Laptop()

    # Delegasi ke Komputer
    def ngoding(self):
        print(f"{self.nama} sedang menulis kode...")
        self.laptop.compile_code()

    def ambil_library(self, lib):
        self.laptop.ambil_library(lib)


# objek
mahasiswi = Mahasiswi("Amethyst")


# program
mahasiswi.ngoding()
mahasiswi.ambil_library("pygame")
