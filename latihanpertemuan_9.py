class LoginRequiredMixin:
    def jalankan(self, permintaan):
        print("Mengecek status Login...")
        if not permintaan.user.sudah_login:
            return "Harus login dulu"
        return super().jalankan(permintaan)

class PermissionRequiredMixin:
    def jalankan(self, permintaan):
        print("Mengecek Permission...")
        if not permintaan.user.punya_izin:
            return "Akses ditolak"
        return super().jalankan(permintaan)

class Base:
    def jalankan(self, permintaan):
        print("Semua valid! Menampilkan halaman...")

class MyView(LoginRequiredMixin, PermissionRequiredMixin, Base):
    pass

#  user dan permintaan
class User:
    def __init__(self, sudah_login, punya_izin):
        self.sudah_login = sudah_login
        self.punya_izin = punya_izin

class Permintaan:
    def __init__(self, user):
        self.user = user


# output
print("--- Menjalankan MyView ---")
user1 = User(sudah_login=True, punya_izin=True)
permintaan = Permintaan(user1)

view = MyView()
view.jalankan(permintaan)

print("\nUrutan MRO:")
for cls in MyView.__mro__:
    print(cls.__name__)
