# =========================================
# SISTEM PAKAR DIAGNOSA PENYAKIT AYAM
# METODE: FORWARD CHAINING
# =========================================

# Daftar gejala
gejala = {
    "G01": "Nafsu makan menurun",
    "G02": "Ayam terlihat lemas",
    "G03": "Diare",
    "G04": "Bulu ayam kusam",
    "G05": "Keluar lendir dari hidung",
    "G06": "Ayam sesak napas",
    "G07": "Mata ayam berair",
    "G08": "Ayam sering bersin",
    "G09": "Pembengkakan pada kepala",
    "G10": "Ayam mati mendadak"
}

# Daftar penyakit
penyakit = {
    "P01": "Kolera Ayam",
    "P02": "Flu Burung",
    "P03": "Newcastle Disease",
    "P04": "Bronchitis",
    "P05": "Coryza"
}

# Basis aturan (rule IF-THEN)
rules = {
    "P01": ["G01", "G02", "G03", "G04"],
    "P02": ["G02", "G06", "G07", "G10"],
    "P03": ["G01", "G03", "G08", "G09"],
    "P04": ["G05", "G06", "G08"],
    "P05": ["G05", "G07", "G09"]
}

# =========================================
# INPUT GEJALA
# =========================================
print("=== SISTEM PAKAR DIAGNOSA PENYAKIT AYAM ===")
print("Pilih gejala yang dialami ayam dengan memasukkan nomor gejala yang dipisahkan koma (contoh: 1,3,5)\n")

# Tampilkan daftar gejala dengan nomor
for i, (kode, nama) in enumerate(gejala.items(), start=1):
    print(f"{i}. {nama} ({kode})")

print()

# Input pilihan gejala
pilihan = input("Masukkan nomor gejala yang berlaku (pisahkan dengan koma): ")

# Parse input dan kumpulkan fakta
fakta = []
if pilihan.strip():
    nomor_terpilih = [int(x.strip()) for x in pilihan.split(',') if x.strip().isdigit()]
    gejala_list = list(gejala.keys())
    for nomor in nomor_terpilih:
        if 1 <= nomor <= len(gejala_list):
            fakta.append(gejala_list[nomor - 1])

# =========================================
# PROSES FORWARD CHAINING
# =========================================
hasil_diagnosa = []

for kode_penyakit, syarat in rules.items():
    if all(gejala in fakta for gejala in syarat):
        hasil_diagnosa.append(penyakit[kode_penyakit])

# =========================================
# OUTPUT HASIL
# =========================================
print("\n=== HASIL DIAGNOSA ===")

if hasil_diagnosa:
    for hasil in hasil_diagnosa:
        print(f"- Ayam terdiagnosa: {hasil}")
else:
    print("Penyakit tidak dapat didiagnosa berdasarkan gejala yang dimasukkan.")