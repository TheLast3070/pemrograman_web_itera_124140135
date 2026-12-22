
from library import Library
from library_item import Book, Magazine


# Membuat objek perpustakaan
perpustakaan = Library("Perpustakaan ITERA")


# Menambahkan data awal
perpustakaan.tambah_item(
    Book("B001", "Laskar Pelangi", "Andrea Hirata", 2005)
)

perpustakaan.tambah_item(
    Book("B002", "Bumi", "Tere Liye", 2014)
)

perpustakaan.tambah_item(
    Magazine("M001", "National Geographic", "Edisi 10", "Desember")
)


# Fungsi untuk menampilkan menu
def tampilkan_menu():
    print("\n================================")
    print("   SISTEM MANAJEMEN PERPUSTAKAAN")
    print("================================")
    print("1. Tambah Buku")
    print("2. Tambah Majalah")
    print("3. Tampilkan Katalog")
    print("4. Cari Item Berdasarkan ID")
    print("5. Cari Item Berdasarkan Judul")
    print("6. Pinjam Item")
    print("7. Kembalikan Item")
    print("8. Keluar")
    print("================================")


# Program utama
while True:

    tampilkan_menu()
    pilihan = input("Pilih menu (1-8): ")

    # Menu 1: Tambah Buku
    if pilihan == "1":
        print("\n=== TAMBAH BUKU ===")

        item_id = input("Masukkan ID buku: ")
        judul = input("Masukkan judul buku: ")
        penulis = input("Masukkan nama penulis: ")

        try:
            tahun = int(input("Masukkan tahun terbit: "))

            buku = Book(item_id, judul, penulis, tahun)
            perpustakaan.tambah_item(buku)

        except ValueError:
            print("Tahun harus berupa angka!")

    # Menu 2: Tambah Majalah
    elif pilihan == "2":
        print("\n=== TAMBAH MAJALAH ===")

        item_id = input("Masukkan ID majalah: ")
        judul = input("Masukkan judul majalah: ")
        edisi = input("Masukkan edisi: ")
        bulan = input("Masukkan bulan terbit: ")

        majalah = Magazine(item_id, judul, edisi, bulan)
        perpustakaan.tambah_item(majalah)

    # Menu 3: Tampilkan Katalog
    elif pilihan == "3":
        perpustakaan.tampilkan_katalog()

    # Menu 4: Cari Berdasarkan ID
    elif pilihan == "4":
        print("\n=== PENCARIAN BERDASARKAN ID ===")

        item_id = input("Masukkan ID item: ")
        hasil = perpustakaan.cari_berdasarkan_id(item_id)

        if hasil:
            print(hasil.get_detail())
        else:
            print("Item tidak ditemukan.")

    # Menu 5: Cari Berdasarkan Judul
    elif pilihan == "5":
        print("\n=== PENCARIAN BERDASARKAN JUDUL ===")

        judul = input("Masukkan judul yang dicari: ")
        hasil = perpustakaan.cari_berdasarkan_judul(judul)

        if hasil:
            for item in hasil:
                print(item.get_detail())
        else:
            print("Item tidak ditemukan.")

    # Menu 6: Pinjam Item
    elif pilihan == "6":
        print("\n=== PEMINJAMAN ITEM ===")

        item_id = input("Masukkan ID item: ")
        hasil = perpustakaan.cari_berdasarkan_id(item_id)

        if hasil:
            hasil.pinjam()
        else:
            print("Item tidak ditemukan.")

    # Menu 7: Kembalikan Item
    elif pilihan == "7":
        print("\n=== PENGEMBALIAN ITEM ===")

        item_id = input("Masukkan ID item: ")
        hasil = perpustakaan.cari_berdasarkan_id(item_id)

        if hasil:
            hasil.kembalikan()
        else:
            print("Item tidak ditemukan.")

    # Menu 8: Keluar
    elif pilihan == "8":
        print("\nTerima kasih telah menggunakan sistem perpustakaan!")
        break

    else:
        print("Pilihan tidak valid. Silakan pilih menu 1-8.")