class Kendaraan:
    def __init__(self, model, roda):
        self.model = model
        self.roda = roda

    def jalan(self):
        return f"{self.model} dengan {self.roda} roda sedang berjalan."


class Mobil(Kendaraan):
    def __init__(self, model, merek):
        super().__init__(model, roda=4)
        self.merek = merek

    def jalan(self):       # override method 
        return f"Mobil {self.merek} tipe {self.model} melaju di jalan raya."


class Motor(Kendaraan):
    def __init__(self, model, merek):
        super().__init__(model, roda=2)
        self.merek = merek
     
    def jalan(self):       # override method
        return f"Motor {self.merek} tipe {self.model} melaju di jalur motor."

# duck typing
def test_kendaraan(kendaraan):
    print(kendaraan.jalan())



# objek
mobil1 = Mobil("Palisade", "Hyundai")
motor1 = Motor("Vario", "Honda")

# dengan fungsi umum
test_kendaraan(mobil1)
test_kendaraan(motor1)

# dengan class induk
kendaraan_umum = Kendaraan("Sepeda", 2)
test_kendaraan(kendaraan_umum)
