
# Praktikum PAW Pertemuan 5
# Class dan Object

# 1. Membuat class Mahasiswa
class Mahasiswa:

    # Constructor
    def __init__(self, nama, nim, program_studi):
        self.nama = nama
        self.nim = nim
        self.program_studi = program_studi

    # Method untuk menampilkan informasi
    def tampilkan_info(self):
        print(f"Nama          : {self.nama}")
        print(f"NIM           : {self.nim}")
        print(f"Program Studi : {self.program_studi}")

    # Method untuk memperkenalkan diri
    def perkenalan(self):
        print(f"Halo, nama saya {self.nama} dari {self.program_studi}.")


# 2. Membuat object mahasiswa
mahasiswa1 = Mahasiswa(
    "Baginda",
    "124140135",
    "Teknik Informatika"
)

mahasiswa2 = Mahasiswa(
    "Andi",
    "124140120",
    "Teknik Informatika"
)


# 3. Menampilkan informasi mahasiswa
print("=== DATA MAHASISWA 1 ===")
mahasiswa1.tampilkan_info()
mahasiswa1.perkenalan()

print("\n=== DATA MAHASISWA 2 ===")
mahasiswa2.tampilkan_info()
mahasiswa2.perkenalan()


# 4. Mengakses attribute secara langsung
print("\n=== AKSES ATTRIBUTE ===")
print("Nama mahasiswa 1:", mahasiswa1.nama)
print("NIM mahasiswa 2 :", mahasiswa2.nim)