class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    

    def describe_restaurant(self):
        print(f"{self.restaurant_name} hadir dengan masakan {self.cuisine_type} yang memiliki cita rasa yang legendaris.")

    def open_restaurant(self):
        print(f'{self.restaurant_name} OPEN NOW!!')


restaurant = Restaurant('Pagi Sore', 'Padang')

print(f"Nama restauratnya adalah {restaurant.restaurant_name}.")
print(f"Restaurant dengan tipe masakan {restaurant.cuisine_type} dengan cita rasa yang autentik. ")
restaurant.describe_restaurant()
restaurant.open_restaurant()
