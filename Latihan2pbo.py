class Restaurant: 

    def __init__(self, restaurant_name, cuisine_type, number_served=0):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.number_served = number_served  

    def describe_restaurant(self):
        print(f"{self.restaurant_name} specializes in {self.cuisine_type}")
        
    def open_restaurant(self):
        print(f"Restaurant {self.restaurant_name} is now open!")
    
    def set_number_served(self, new_number):
        self.number_served = new_number
        print(f"Jumlah pelanggan yang dilayani diatur menjadi {self.number_served}.")
    
    def increment_number_served(self, additional):
        self.number_served += additional
        print(f"Jumlah pelanggan bertambah {additional}. Total sekarang: {self.number_served}.")



restaurant = Restaurant('Sederhana', 'Padang')

# 1. Cetak jumlah pelanggan yang telah dilayani (Awal)
print(f"Jumlah pelanggan awal: {restaurant.number_served}")

# 2. Ubah nilai ini secara langsung dan cetak lagi
restaurant.number_served = 20
print(f"Jumlah pelanggan setelah diubah langsung: {restaurant.number_served}")

# 3. Panggil metode set_number_served() dengan angka baru dan cetak nilainya lagi
restaurant.set_number_served(60)
# print(f"Jumlah pelanggan setelah set_number_served: {restaurant.number_served}")

# 4. Panggil metode increment_number_served() dengan angka tambahan (misal: pelanggan hari ini)
restaurant.increment_number_served(25)
print(f"Jumlah pelanggan akhir: {restaurant.number_served}")

# Menampilkan info restoran
restaurant.describe_restaurant()
restaurant.open_restaurant()

