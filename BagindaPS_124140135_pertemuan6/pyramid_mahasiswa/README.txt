# RESTful API Manajemen Matakuliah

## Identitas
- Nama: Baginda
- NIM: 124140135
- Program Studi: Teknik Informatika
- Mata Kuliah: Pemrograman Aplikasi Web

## Deskripsi Proyek
Proyek ini merupakan RESTful API untuk mengelola data mata kuliah menggunakan framework Pyramid dan database PostgreSQL.

API menyediakan fitur CRUD (Create, Read, Update, Delete) untuk menambahkan, menampilkan, memperbarui, dan menghapus data mata kuliah.

## Teknologi yang Digunakan
- Python
- Pyramid Framework
- SQLAlchemy
- PostgreSQL
- Alembic
- PowerShell

## Struktur Data Matakuliah
Tabel `matakuliah` memiliki kolom:
- `id`: ID mata kuliah sebagai primary key.
- `kode_mk`: Kode mata kuliah dan harus unik.
- `nama_mk`: Nama mata kuliah.
- `sks`: Jumlah SKS.
- `semester`: Semester mata kuliah.

## Endpoint API

| Method | Endpoint | Fungsi |
|---|---|---|
| GET | `/api/matakuliah` | Menampilkan semua mata kuliah |
| GET | `/api/matakuliah/{id}` | Menampilkan mata kuliah berdasarkan ID |
| POST | `/api/matakuliah` | Menambahkan mata kuliah |
| PUT | `/api/matakuliah/{id}` | Memperbarui mata kuliah |
| DELETE | `/api/matakuliah/{id}` | Menghapus mata kuliah |

## Contoh Data JSON

```json
{
  "kode_mk": "IF101",
  "nama_mk": "Algoritma dan Pemrograman",
  "sks": 3,
  "semester": 1
}
```

## Cara Menjalankan Proyek

1. Aktifkan virtual environment.
2. Masuk ke folder project.
3. Jalankan server Pyramid:

```powershell
pserve development.ini --reload
```

4. Akses API melalui:

```text
http://localhost:6543/api/matakuliah
```

## Hasil Pengujian
Seluruh operasi CRUD telah diuji menggunakan PowerShell `Invoke-RestMethod` dan berhasil dijalankan.

Data mata kuliah yang tersimpan:
1. IF101 - Algoritma dan Pemrograman Lanjut.
2. IF102 - Struktur Data.
3. IF103 - Basis Data.

## Database
Database menggunakan PostgreSQL dengan pengelolaan skema melalui Alembic Migration.