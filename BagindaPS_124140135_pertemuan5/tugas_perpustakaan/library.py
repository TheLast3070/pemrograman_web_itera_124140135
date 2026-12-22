
# Mengimpor class LibraryItem, Book, dan Magazine
from library_item import LibraryItem

class Library:

    def __init__(self, nama_perpustakaan):
        self.nama_perpustakaan = nama_perpustakaan
        self.__koleksi = []

    # Menambahkan item ke koleksi
    def tambah_item(self, item):
        if not isinstance(item, LibraryItem):
            print("Item harus berupa LibraryItem!")
            return

        # Memeriksa ID agar tidak duplikat
        for koleksi in self.__koleksi:
            if koleksi._item_id == item._item_id:
                print("ID item sudah digunakan!")
                return

        self.__koleksi.append(item)
        print(f"Item '{item._judul}' berhasil ditambahkan.")

    # Menampilkan seluruh katalog
    def tampilkan_katalog(self):
        print(f"\n=== KATALOG {self.nama_perpustakaan.upper()} ===")

        if not self.__koleksi:
            print("Katalog masih kosong.")
            return

        for item in self.__koleksi:
            print(item.get_detail())

    # Mencari item berdasarkan ID
    def cari_berdasarkan_id(self, item_id):
        for item in self.__koleksi:
            if item._item_id.lower() == item_id.lower():
                return item

        return None

    # Mencari item berdasarkan judul
    def cari_berdasarkan_judul(self, judul):
        hasil = []

        for item in self.__koleksi:
            if judul.lower() in item._judul.lower():
                hasil.append(item)

        return hasil