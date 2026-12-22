# Sistem Manajemen Perpustakaan

**Praktikum Pengembangan Aplikasi Web (PAW) – Pertemuan 5**

## Deskripsi

Program Sistem Manajemen Perpustakaan merupakan aplikasi sederhana berbasis Python yang menerapkan konsep Object-Oriented Programming (OOP). Program ini digunakan untuk mengelola data buku dan majalah, menampilkan katalog, mencari item, serta melakukan proses peminjaman dan pengembalian.

## Fitur Program

1. Menambahkan buku.
2. Menambahkan majalah.
3. Menampilkan katalog perpustakaan.
4. Mencari item berdasarkan ID.
5. Mencari item berdasarkan judul.
6. Meminjam item.
7. Mengembalikan item.
8. Memvalidasi ID duplikat dan status peminjaman.

## Struktur Folder

- `latihan/` berisi implementasi materi OOP.
- `tugas_perpustakaan/` berisi program utama sistem manajemen perpustakaan.
- `README.md` berisi dokumentasi proyek.

## Konsep OOP yang Diterapkan

- **Class dan Object:** Membuat class LibraryItem, Book, Magazine, dan Library.
- **Inheritance:** Class Book dan Magazine mewarisi class LibraryItem.
- **Encapsulation:** Melindungi atribut private seperti `__is_dipinjam` dan `__koleksi`.
- **Property:** Menggunakan `@property` untuk membaca status peminjaman.
- **Polymorphism:** Mengimplementasikan method `get_detail()` sesuai jenis item.
- **Abstract Class:** Menggunakan ABC dan abstractmethod pada LibraryItem.

## Cara Menjalankan

Pastikan Python sudah terinstal, kemudian buka terminal pada folder utama proyek dan jalankan:

```bash
python tugas_perpustakaan/main.py
```

## Data Awal

- B001 – Laskar Pelangi
- B002 – Bumi
- M001 – National Geographic

## Identitas

- Nama: Baginda Parulian Siregar
- NIM: 124140135
- Program Studi: Teknik Informatika
- Institusi: Institut Teknologi Sumatera