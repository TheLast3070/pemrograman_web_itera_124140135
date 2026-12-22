
# Praktikum PAW Pertemuan 5
# Inheritance (Pewarisan)

# 1. Parent Class
class Hewan:

    def __init__(self, nama, umur):
        self.nama = nama
        self.umur = umur

    def tampilkan_info(self):
        print(f"Nama : {self.nama}")
        print(f"Umur : {self.umur} tahun")

    def bersuara(self):
        print("Hewan mengeluarkan suara.")


# 2. Child Class Kucing
class Kucing(Hewan):

    def __init__(self, nama, umur, warna):
        super().__init__(nama, umur)
        self.warna = warna

    def bersuara(self):
        print("Meong! Meong!")

    def tampilkan_warna(self):
        print(f"Warna : {self.warna}")


# 3. Child Class Anjing
class Anjing(Hewan):

    def __init__(self, nama, umur, ras):
        super().__init__(nama, umur)
        self.ras = ras

    def bersuara(self):
        print("Guk! Guk!")

    def tampilkan_ras(self):
        print(f"Ras   : {self.ras}")


# 4. Membuat objek
kucing1 = Kucing("Milo", 2, "Oren")
anjing1 = Anjing("Bruno", 3, "Golden Retriever")


# 5. Menampilkan informasi kucing
print("=== DATA KUCING ===")
kucing1.tampilkan_info()
kucing1.tampilkan_warna()
kucing1.bersuara()

# 6. Menampilkan informasi anjing
print("\n=== DATA ANJING ===")
anjing1.tampilkan_info()
anjing1.tampilkan_ras()
anjing1.bersuara()