class Mobil:
    def move(self):
        print(" MOBIL MULAI BERJALAN")
    
class Motor:
    def move(self):
        print(" MOTOR MULAI BERJALAN")
    
class Kapal:
    def move(self):
        print(" KAPAL MULAI BERJALAN")
    
class KeretaApi:
    def move(self):
        print(" KERETA API MULAI BERJALAN")

        
class Travel:
    def __init__(self, transportasi):
        self.transportasi = transportasi

    def perjalanan(self):
        print('Mesin dinyalakan...')
        return self.transportasi.move()

# =======================
trav1 = Travel(Mobil())
trav2 = Travel(Motor())
trav3 = Travel(Kapal())

trav1.perjalanan()
trav2.perjalanan()
trav3.perjalanan()