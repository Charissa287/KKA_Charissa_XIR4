# ======================================
# PROGRAM LATIHAN PYTHON DASAR (SINGLE FILE)
# ======================================

# 1. Variabel dan Tipe Data
angka_int = 10
angka_float = 3.14
teks_str = "Hello"
buah_list = ["apel", "jeruk", "mangga"]

print("=== Tipe Data ===")
print(type(angka_int))
print(type(angka_float))
print(type(teks_str))
print(type(buah_list))
print()


# 2. List dan Manipulasi
belanja = ["beras", "minyak", "telur"]

belanja.append("gula")
belanja.append("kopi")

print("=== Daftar Belanja ===")
for item in belanja:
    print("-", item)
print()


# 3. Dictionary dan Total Harga
harga = {
    "beras": 12000,
    "minyak": 17000,
    "telur": 24000,
    "gula": 15000,
    "kopi": 20000
}

total = sum(harga.values())
print("=== Total Harga Belanjaan ===")
print("Total:", total)
print()


# 4. Fungsi (Luas & Keliling Persegi Panjang)
def persegi_panjang(panjang, lebar):
    luas = panjang * lebar
    keliling = 2 * (panjang + lebar)
    return luas, keliling

luas, kel = persegi_panjang(5, 3)
print("=== Persegi Panjang ===")
print("Luas:", luas)
print("Keliling:", kel)
print()


# 5. Percabangan (Kategori Usia)
usia = 17

print("=== Kategori Usia ===")
if 0 <= usia <= 13:
    print("Anak")
elif 14 <= usia <= 24:
    print("Remaja")
elif 25 <= usia <= 49:
    print("Dewasa")
elif usia >= 50:
    print("Lansia")
else:
    print("Usia tidak valid")
