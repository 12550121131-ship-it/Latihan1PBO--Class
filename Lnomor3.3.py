print("Berikan 2 angka untuk di jumlahkan!")
try:
    a = int(input("masukkan angka pertama: "))
    b = int(input("masukkan angka kedua: "))
    hasil = a + b
    print(hasil)
except ValueError:
    print("Input tidak valid, harap masukkan angka saja!")
