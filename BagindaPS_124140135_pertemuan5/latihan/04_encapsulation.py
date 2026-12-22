
# Praktikum PAW Pertemuan 5
# Encapsulation (Enkapsulasi)

class RekeningBank:

    def __init__(self, nama, saldo):
        self.nama = nama
        self.__saldo = saldo

    # Getter menggunakan property
    @property
    def saldo(self):
        return self.__saldo

    # Setter menggunakan property
    @saldo.setter
    def saldo(self, jumlah):
        if jumlah >= 0:
            self.__saldo = jumlah
        else:
            print("Saldo tidak boleh negatif!")

    # Method untuk setor uang
    def setor(self, jumlah):
        if jumlah > 0:
            self.__saldo += jumlah
            print(f"Berhasil setor Rp{jumlah}")
        else:
            print("Jumlah setor harus lebih dari 0!")

    # Method untuk tarik uang
    def tarik(self, jumlah):
        if jumlah > 0 and jumlah <= self.__saldo:
            self.__saldo -= jumlah
            print(f"Berhasil tarik Rp{jumlah}")
        else:
            print("Penarikan gagal!")

    # Menampilkan informasi rekening
    def tampilkan_info(self):
        print(f"Nama pemilik : {self.nama}")
        print(f"Saldo        : Rp{self.__saldo}")


# Membuat objek rekening
rekening1 = RekeningBank("Baginda", 500000)

print("=== SALDO AWAL ===")
rekening1.tampilkan_info()

# Melakukan penyetoran
print("\n=== SETOR UANG ===")
rekening1.setor(200000)
rekening1.tampilkan_info()

# Melakukan penarikan
print("\n=== TARIK UANG ===")
rekening1.tarik(100000)
rekening1.tampilkan_info()

# Menggunakan property setter
print("\n=== MENGUBAH SALDO ===")
rekening1.saldo = 800000
rekening1.tampilkan_info()

# Menguji validasi saldo
print("\n=== UJI VALIDASI ===")
rekening1.saldo = -50000
rekening1.tampilkan_info()