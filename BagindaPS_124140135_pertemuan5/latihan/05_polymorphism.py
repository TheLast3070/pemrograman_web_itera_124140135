
# Praktikum PAW Pertemuan 5
# Polymorphism (Polimorfisme)

# 1. Parent Class
class Kendaraan:

    def __init__(self, nama):
        self.nama = nama

    def bergerak(self):
        print("Kendaraan sedang bergerak.")


# 2. Child Class Mobil
class Mobil(Kendaraan):

    def bergerak(self):
        print(f"{self.nama} bergerak menggunakan empat roda.")


# 3. Child Class Motor
class Motor(Kendaraan):

    def bergerak(self):
        print(f"{self.nama} bergerak menggunakan dua roda.")


# 4. Child Class Pesawat
class Pesawat(Kendaraan):

    def bergerak(self):
        print(f"{self.nama} bergerak dengan cara terbang.")


# 5. Membuat objek
kendaraan1 = Mobil("Toyota Avanza")
kendaraan2 = Motor("Honda Vario")
kendaraan3 = Pesawat("Garuda Indonesia")


# 6. Menggunakan polymorphism
daftar_kendaraan = [
    kendaraan1,
    kendaraan2,
    kendaraan3
]

print("=== POLYMORPHISM KENDARAAN ===")

for kendaraan in daftar_kendaraan:
    kendaraan.bergerak()