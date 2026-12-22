
from abc import ABC, abstractmethod


# Abstract class sebagai dasar semua item perpustakaan
class LibraryItem(ABC):

    def __init__(self, item_id, judul):
        self._item_id = item_id
        self._judul = judul
        self.__is_dipinjam = False

    # Property untuk mengetahui status peminjaman
    @property
    def is_dipinjam(self):
        return self.__is_dipinjam

    # Method untuk meminjam item
    def pinjam(self):
        if not self.__is_dipinjam:
            self.__is_dipinjam = True
            print(f"{self._judul} berhasil dipinjam.")
        else:
            print(f"{self._judul} sedang dipinjam.")

    # Method untuk mengembalikan item
    def kembalikan(self):
        if self.__is_dipinjam:
            self.__is_dipinjam = False
            print(f"{self._judul} berhasil dikembalikan.")
        else:
            print(f"{self._judul} belum dipinjam.")

    # Abstract method yang wajib dibuat subclass
    @abstractmethod
    def get_detail(self):
        pass


# Subclass Book
class Book(LibraryItem):

    def __init__(self, item_id, judul, penulis, tahun):
        super().__init__(item_id, judul)
        self.penulis = penulis
        self.tahun = tahun

    # Implementasi abstract method
    def get_detail(self):
        status = "Dipinjam" if self.is_dipinjam else "Tersedia"

        return (
            f"[BUKU] ID: {self._item_id} | "
            f"Judul: {self._judul} | "
            f"Penulis: {self.penulis} | "
            f"Tahun: {self.tahun} | "
            f"Status: {status}"
        )


# Subclass Magazine
class Magazine(LibraryItem):

    def __init__(self, item_id, judul, edisi, bulan):
        super().__init__(item_id, judul)
        self.edisi = edisi
        self.bulan = bulan

    # Implementasi abstract method
    def get_detail(self):
        status = "Dipinjam" if self.is_dipinjam else "Tersedia"

        return (
            f"[MAJALAH] ID: {self._item_id} | "
            f"Judul: {self._judul} | "
            f"Edisi: {self.edisi} | "
            f"Bulan: {self.bulan} | "
            f"Status: {status}"
        )