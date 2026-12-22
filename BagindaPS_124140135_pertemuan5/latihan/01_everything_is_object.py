
# Praktikum PAW Pertemuan 5
# Everything in Python is an Object

# 1. Membuat beberapa objek
angka = 42
pesan = "Praktikum Pemrograman Web ITERA"
daftar_nilai = [85, 90, 78]

# 2. Melihat tipe objek
print("Tipe objek angka        :", type(angka))
print("Tipe objek pesan        :", type(pesan))
print("Tipe objek daftar_nilai :", type(daftar_nilai))

# 3. Menggunakan method bawaan string
print("\nManipulasi string:")
print("Huruf besar :", pesan.upper())
print("Pecah kata  :", pesan.split(" "))

# 4. Membuktikan bahwa fungsi juga merupakan objek
def salam():
    return "Halo dari fungsi!"

print("\nTipe objek fungsi salam :", type(salam))
print("Identitas memori        :", hex(id(salam)))