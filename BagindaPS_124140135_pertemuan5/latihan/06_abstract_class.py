
# Praktikum PAW Pertemuan 5
# Abstract Class dan Abstract Method

from abc import ABC, abstractmethod


# 1. Membuat Abstract Class
class Bentuk(ABC):

    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def hitung_luas(self):
        pass

    def tampilkan_nama(self):
        print(f"Nama bentuk: {self.nama}")


# 2. Child Class Persegi
class Persegi(Bentuk):

    def __init__(self, sisi):
        super().__init__("Persegi")
        self.sisi = sisi

    def hitung_luas(self):
        return self.sisi * self.sisi


# 3. Child Class Lingkaran
class Lingkaran(Bentuk):

    def __init__(self, jari_jari):
        super().__init__("Lingkaran")
        self.jari_jari = jari_jari

    def hitung_luas(self):
        return 3.14 * self.jari_jari * self.jari_jari


# 4. Membuat objek
persegi1 = Persegi(5)
lingkaran1 = Lingkaran(7)


# 5. Menampilkan hasil
print("=== PERHITUNGAN LUAS BENTUK ===")

persegi1.tampilkan_nama()
print(f"Luas: {persegi1.hitung_luas()}")

print()

lingkaran1.tampilkan_nama()
print(f"Luas: {lingkaran1.hitung_luas()}")