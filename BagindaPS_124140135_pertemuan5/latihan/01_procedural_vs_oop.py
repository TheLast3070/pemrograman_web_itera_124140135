
# Praktikum PAW Pertemuan 5
# Procedural vs Object-Oriented Programming

# ==================================
# 1. Pendekatan Procedural
# ==================================

print("=== PEMROGRAMAN PROCEDURAL ===")

nama_procedural = "Baginda"
saldo_procedural = 100000

def tampilkan_saldo(nama, saldo):
    print(f"Nama: {nama}")
    print(f"Saldo: Rp{saldo}")

def setor_uang(saldo, jumlah):
    return saldo + jumlah

tampilkan_saldo(nama_procedural, saldo_procedural)

saldo_procedural = setor_uang(saldo_procedural, 50000)

print("Setelah setor uang:")
tampilkan_saldo(nama_procedural, saldo_procedural)


# ==================================
# 2. Pendekatan OOP
# ==================================

print("\n=== PEMROGRAMAN OOP ===")

class Rekening:
    def __init__(self, nama, saldo):
        self.nama = nama
        self.saldo = saldo

    def tampilkan_saldo(self):
        print(f"Nama: {self.nama}")
        print(f"Saldo: Rp{self.saldo}")

    def setor_uang(self, jumlah):
        self.saldo += jumlah


rekening1 = Rekening("Baginda", 100000)

rekening1.tampilkan_saldo()

rekening1.setor_uang(50000)

print("Setelah setor uang:")
rekening1.tampilkan_saldo()