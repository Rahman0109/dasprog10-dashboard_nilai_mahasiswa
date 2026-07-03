import os
import pandas as pd
import matplotlib.pyplot as plt

print("Folder aktif:")
print(os.getcwd())

print("\nIsi folder aktif:")
print(os.listdir())

data = pd.read_csv('nilai_mahasiswa.csv', sep=';')
print(data.columns)
# Menampilkan informasi dasar
print("=== INFORMASI DATA ===")
print("Jumlah Data :", len(data))
print("Rata-rata Nilai :", data['Nilai'].mean())
print("Nilai Maksimum :", data['Nilai'].max())
print("Nilai Minimum :", data['Nilai'].min())

# ==========================
# LINE CHART
# ==========================
plt.figure(figsize=(8, 5))
plt.plot(
    data['Nama'],
    data['Nilai'],
    marker='o',
    label='Nilai Mahasiswa'
)

plt.title('Tren Nilai Mahasiswa')
plt.xlabel('Nama Mahasiswa')
plt.ylabel('Nilai')
plt.legend()
plt.grid(True)
plt.show()

# ==========================
# BAR CHART
# ==========================
plt.figure(figsize=(8, 5))
plt.bar(
    data['Nama'],
    data['Nilai'],
    label='Nilai'
)

plt.title('Perbandingan Nilai Mahasiswa')
plt.xlabel('Nama Mahasiswa')
plt.ylabel('Nilai')
plt.legend()
plt.show()

# ==========================
# PIE CHART
# ==========================
def kategori(nilai):
    if nilai >= 85:
        return 'A'
    elif nilai >= 75:
        return 'B'
    else:
        return 'C'

data['Kategori'] = data['Nilai'].apply(kategori)

kategori_count = data['Kategori'].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(
    kategori_count,
    labels=kategori_count.index,
    autopct='%1.1f%%'
)

plt.title('Persentase Kategori Nilai')
plt.legend(kategori_count.index)
plt.show()