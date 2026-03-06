class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
    

    def describe_restaurant(self):
        print(f"{self.restaurant_name} hadir dengan masakan {self.cuisine_type} yang memiliki cita rasa yang legendaris.")

    def open_restaurant(self):
        print(f'{self.restaurant_name} OPEN NOW!!')



restaurant = Restaurant('Pagi Sore', 'Padang')

restaurant.describe_restaurant()



restaurant1 = Restaurant('Sindang Reret', 'Sunda')

restaurant1.describe_restaurant()



restaurant2 = Restaurant('Rumah Makan Tabona', 'Medan')

restaurant2.describe_restaurant()



restaurant3 = Restaurant('Tinoor Asli Manado', 'Manado')

restaurant3.describe_restaurant()
