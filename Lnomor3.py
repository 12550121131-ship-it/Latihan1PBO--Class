class User:
    """A simple attempt to model a cat"""

    def __init__(self, first_name , last_name, age, gender, religion):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.gender = gender
        self.religion = religion

    def describe_user(self):
        print(f"Perkenalkan nama saya {self.first_name, self.last_name}, saya berusia {self.age} tahun, berjenis kelamin {self.gender} dan beragama {self.religion}")


    def greet_user(self):
        print(f"Salam dari saya {self.first_name, self.last_name}, sampai jumpa lagi!")


user = User('Xara', 'Aliza', 15, 'perempuan', 'Katolik')

print(f"Nama saya {user.first_name, user.last_name}")
print(f"Umur saya {user.age} tahun.")
print(f"Jenis kelamin saya {user.gender}")
print(f"dan Saya beragama {user.religion}")
user.describe_user()
user.greet_user()



user1 = User("Bawana", "Raja", 14, 'laki-laki', 'Kristen')

print(f"Nama saya {user1.first_name, user1.last_name}")
print(f"Umur saya {user1.age} tahun.")
print(f"Jenis kelamin saya {user1.gender}")
print(f"dan Saya beragama {user1.religion}")
user1.describe_user()
user1.greet_user()



user2 = User('Oviena', 'Almira', 10, 'perempuan', 'Islam')

print(f"Nama saya {user2.first_name, user2.last_name}")
print(f"Umur saya {user2.age} tahun.")
print(f"Jenis kelamin saya {user2.gender}")
print(f"dan Saya beragama {user2.religion}")
user2.describe_user()
user2.greet_user()