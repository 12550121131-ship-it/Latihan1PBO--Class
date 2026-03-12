
class User:
    
    def __init__(self, first_name, last_name, email, location):
        
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.location = location
        self.login_attempts = 0 
    
    def describe_user(self):
        print(f"\nUser Profile:")
        print(f"  Name: {self.first_name} {self.last_name}")
        print(f"  Email: {self.email}")
        print(f"  Location: {self.location}")
    
    def greet_user(self):
        print(f"\nWelcome, {self.first_name} {self.last_name}!")
    
    def increment_login_attempts(self):
        self.login_attempts += 1
        print(f"Login attempts bertambah menjadi {self.login_attempts}.")
    
    def reset_login_attempts(self):
        self.login_attempts = 0
        print(f"Login attempts telah direset menjadi {self.login_attempts}.")


user1 = User('Xara', 'Aliza', 'xraliza@gmail.com', 'Bandung')
user2 = User('Rayyan', 'Asyafiq', 'fiqray@gmail.com', 'Yogyakarta')
user3 = User('Oleander', 'Syaquila', 'syaolen@gmail.com', 'Aceh')
user4 = User('Elathar', 'Zidana', 'elzidan@gmail.com', 'Bali')


user1.describe_user()
user1.greet_user()

user2.describe_user()
user2.greet_user()

user3.describe_user()
user3.greet_user()

user4.describe_user()
user4.greet_user()



print("\n--- Demonstrasi Login Attempts ---")

# 1. Panggil increment_login_attempts() beberapa kali
user1.increment_login_attempts()
user4.increment_login_attempts()
user3.increment_login_attempts()
user4.increment_login_attempts()
user2.increment_login_attempts()
user4.increment_login_attempts()
user4.increment_login_attempts()

# 2. Cetak nilai login_attempts untuk memastikan nilainya telah ditambah dengan benar
print(f"Nilai login_attempts saat ini: {user4.login_attempts}")

# 3. Panggil reset_login_attempts()
user4.reset_login_attempts()

# 4. Cetak login_attempts lagi untuk memastikan nilainya telah diatur ulang menjadi 0
print(f"Nilai login_attempts setelah reset: {user4.login_attempts}")
