import unittest

# Fungsi kalkulator
def tambah(a, b):
    return a + b

def kurang(a, b):
    return a - b

def kali(a, b):
    return a * b

def bagi(a, b):
    if b == 0:
        raise ValueError("Pembagian dengan nol tidak diperbolehkan")
    return a / b

def kalkulator_interaktif():
    print("=== KALKULATOR SEDERHANA ===")
    print("Operasi: +  -  *  /")

    try:
        a = float(input("Masukkan angka pertama: "))
        operasi = input("Pilih operasi (+ - * /): ")
        b = float(input("Masukkan angka kedua: "))

        if operasi == "+":
            print("Hasil:", tambah(a, b))
        elif operasi == "-":
            print("Hasil:", kurang(a, b))
        elif operasi == "*":
            print("Hasil:", kali(a, b))
        elif operasi == "/":
            print("Hasil:", bagi(a, b))
        else:
            print("Operasi tidak dikenali.")
    except ValueError as e:
        print("Error:", e)

# Unit test
class TestKalkulator(unittest.TestCase):
    def test_tambah(self):
        self.assertEqual(tambah(5, 3), 8)
        self.assertEqual(tambah(-5, -3), -8)

    def test_kurang(self):
        self.assertEqual(kurang(3, 1), 2)
        self.assertEqual(kurang(-3, 1), -4)

    def test_kali(self):
        self.assertEqual(kali(2, 4), 8)
        self.assertEqual(kali(-2, -4), 8)

    def test_bagi(self):
        self.assertEqual(bagi(10, 2), 5)
        self.assertEqual(bagi(-10, -2), 5)
        with self.assertRaises(ValueError):
            bagi(10, 0)

# Jalankan interaktif dan test
if __name__ == "__main__":
    kalkulator_interaktif()
    print("\nMenjalankan unit test...\n")
    unittest.main(exit=False)