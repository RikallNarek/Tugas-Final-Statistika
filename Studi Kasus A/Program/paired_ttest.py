import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import ttest_rel

# ==========================
# LOKASI FOLDER
# ==========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(
    BASE_DIR,
    "../Data/Databest.csv"
)

GRAFIK_DIR = os.path.join(
    BASE_DIR,
    "../Grafik"
)

ANALISIS_DIR = os.path.join(
    BASE_DIR,
    "../Hasil analisis"
)

os.makedirs(GRAFIK_DIR, exist_ok=True)
os.makedirs(ANALISIS_DIR, exist_ok=True)

data = pd.read_csv(DATA_FILE)
data.columns = ["Peserta", "Pre_Test", "Post_Test"]
print(data)

jumlah_peserta = len(data)

pre = data["Pre_Test"]
post = data["Post_Test"]

print("\nNilai Pre-Test")
print(pre)

print("\nNilai Post-Test")
print(post)

# ==========================
# Statistik Deskriptif
# ==========================

print("\n========== STATISTIK DESKRIPTIF ==========")

print("\nPRE-TEST")
print("Mean              :", round(pre.mean(), 2))
print("Median            :", round(pre.median(), 2))
print("Standar Deviasi   :", round(pre.std(), 2))
print("Nilai Minimum     :", pre.min())
print("Nilai Maksimum    :", pre.max())

print("\nPOST-TEST")
print("Mean              :", round(post.mean(), 2))
print("Median            :", round(post.median(), 2))
print("Standar Deviasi   :", round(post.std(), 2))
print("Nilai Minimum     :", post.min())
print("Nilai Maksimum    :", post.max())

# ==========================
# Menghitung Selisih Nilai
# ==========================

data["Selisih"] = post - pre

print("\n========== DATA DENGAN SELISIH ==========")
print(data)
print("\n========== STATISTIK SELISIH ==========")
print("Mean              :", round(data["Selisih"].mean(), 2))
print("Median            :", round(data["Selisih"].median(), 2))
print("Standar Deviasi   :", round(data["Selisih"].std(), 2))
print("Nilai Minimum     :", data["Selisih"].min())
print("Nilai Maksimum    :", data["Selisih"].max())

# ==========================
# Paired T-Test
# ==========================

t_stat, p_value = ttest_rel(post, pre)

print("\n========== HASIL PAIRED T-TEST ==========")
print(f"T-Statistic : {t_stat:.4f}")
print(f"P-Value     : {p_value:.6f}")
print("Tingkat Signifikansi (α): 0.05")

# ==========================
# TABEL HASIL UJI PAIRED T-TEST
# ==========================

tabel_paired = pd.DataFrame({

    "Keterangan": [
        "Metode Pengujian",
        "Jumlah Peserta",
        "T-Statistic",
        "P-Value",
        "Tingkat Signifikansi (α)"
    ],

    "Hasil": [
        "Paired T-Test",
        f"{jumlah_peserta} orang",
        round(t_stat, 4),
        f"{p_value:.6f}",
        "0,05"
    ]

})

print("\n========== TABEL HASIL UJI PAIRED T-TEST ==========")
print(tabel_paired)

# Simpan Excel
file_tabel_excel = os.path.join(
    ANALISIS_DIR,
    "Tabel_Hasil_Uji_Paired_T_Test.xlsx"
)

tabel_paired.to_excel(
    file_tabel_excel,
    index=False
)

# Simpan CSV
file_tabel_csv = os.path.join(
    ANALISIS_DIR,
    "Tabel_Hasil_Uji_Paired_T_Test.csv"
)

tabel_paired.to_csv(
    file_tabel_csv,
    index=False,
    sep=";"
)

print("\nTabel Hasil Uji Paired T-Test berhasil disimpan.")
print(file_tabel_excel)
print(file_tabel_csv)

# ==========================
# SIMPAN HASIL ANALISIS LENGKAP
# ==========================

hasil_file = os.path.join(
    ANALISIS_DIR,
    "Hasil_Paired_T_Test.txt"
)

selisih_rata = post.mean() - pre.mean()

with open(hasil_file, "w") as file:

    file.write("HASIL ANALISIS PAIRED T-TEST\n")
    file.write("============================\n\n")
    
    file.write("Jumlah Peserta : ")
    file.write(f"{jumlah_peserta} orang\n\n")

    # HASIL UJI T
    file.write("HIPOTESIS PENELITIAN\n")
    file.write("--------------------\n\n")

    file.write(
    "H0 : Tidak terdapat perbedaan signifikan "
    "antara nilai Pre-Test dan Post-Test.\n"
    )

    file.write(
    "H1 : Terdapat perbedaan signifikan "
    "antara nilai Pre-Test dan Post-Test.\n\n"
)

    file.write("1. HASIL UJI PAIRED T-TEST\n")
    file.write("--------------------------\n")

    file.write(
        f"T-Statistic : {t_stat:.4f}\n"
    )

    file.write(
        f"P-Value     : {p_value:.6f}\n\n"
    )
    file.write(
        "Tingkat Signifikansi (α) : 0.05\n\n"
    )

    # STATISTIK DESKRIPTIF

    file.write("2. STATISTIK DESKRIPTIF\n")
    file.write("------------------------\n\n")

    file.write("PRE-TEST\n")

    file.write(
        f"Mean              : {pre.mean():.2f}\n"
    )

    file.write(
        f"Median            : {pre.median():.2f}\n"
    )

    file.write(
        f"Standar Deviasi   : {pre.std():.2f}\n"
    )

    file.write(
        f"Nilai Minimum     : {pre.min()}\n"
    )

    file.write(
        f"Nilai Maksimum    : {pre.max()}\n\n"
    )

    file.write("POST-TEST\n")

    file.write(
        f"Mean              : {post.mean():.2f}\n"
    )

    file.write(
        f"Median            : {post.median():.2f}\n"
    )

    file.write(
        f"Standar Deviasi   : {post.std():.2f}\n"
    )

    file.write(
        f"Nilai Minimum     : {post.min()}\n"
    )

    file.write(
        f"Nilai Maksimum    : {post.max()}\n\n"
    )

    # PENINGKATAN

    file.write("3. ANALISIS PENINGKATAN\n")
    file.write("-----------------------\n")

    file.write(
        f"Peningkatan rata-rata : {selisih_rata:.2f} poin\n\n"
    )

    # KESIMPULAN

    file.write("4. KESIMPULAN\n")
    file.write("--------------\n")

    if p_value < 0.05:

        file.write(
            "Terdapat perbedaan yang signifikan "
            "antara nilai Pre-Test dan Post-Test.\n"
        )

        file.write(
            "Pelatihan terbukti memberikan "
            "pengaruh yang efektif.\n"
        )


    else:

        file.write(
            "Tidak terdapat perbedaan yang signifikan "
            "antara nilai Pre-Test dan Post-Test.\n"
        )

print("Hasil analisis lengkap berhasil disimpan")

# ==========================
# SIMPAN DATA HASIL ANALISIS
# ==========================

data_file_hasil = os.path.join(
    ANALISIS_DIR,
    "Data_Hasil_Analisis.csv"
)

data.to_csv(
    data_file_hasil,
    index=False
)

print("Data hasil analisis berhasil disimpan")

# ==========================
# Interpretasi Otomatis
# ==========================

print("\n========== INTERPRETASI HASIL ==========")

alpha = 0.05

if p_value < alpha:
    print("KESIMPULAN:")
    print("Terdapat perbedaan yang signifikan antara nilai Pre-Test dan Post-Test.")
    print("Pelatihan terbukti memberikan pengaruh yang efektif.")

else:
    print("KESIMPULAN:")
    print("Tidak terdapat perbedaan yang signifikan antara nilai Pre-Test dan Post-Test.")
    print("Pelatihan belum terbukti memberikan pengaruh yang efektif.")


# Interpretasi peningkatan nilai

rata_pre = pre.mean()
rata_post = post.mean()

print("\n========== ANALISIS PENINGKATAN ==========")

if rata_post > rata_pre:
    peningkatan = rata_post - rata_pre
    
    print(f"Rata-rata nilai meningkat sebesar {peningkatan:.2f} poin.")
    print("Peserta mengalami peningkatan kemampuan setelah pelatihan.")

elif rata_post < rata_pre:
    penurunan = rata_pre - rata_post
    
    print(f"Rata-rata nilai turun sebesar {penurunan:.2f} poin.")
    print("Terjadi penurunan kemampuan setelah pelatihan.")

else:
    print("Tidak terjadi perubahan rata-rata nilai.")

# ==========================
# VISUALISASI DATA
# ==========================

print("\n========== VISUALISASI DATA ==========")

# =====================================
# 1. HISTOGRAM PRE-TEST DAN POST-TEST
# =====================================

plt.figure(figsize=(8,5))

plt.hist(pre, bins=10, alpha=0.5, label="Pre-Test")
plt.hist(post, bins=10, alpha=0.5, label="Post-Test")

plt.title("Distribusi Nilai Pre-Test dan Post-Test")
plt.xlabel("Nilai")
plt.ylabel("Jumlah Peserta")

plt.legend()
plt.grid(True)
plt.savefig(
    os.path.join(
        GRAFIK_DIR,
        "Histogram_Pre_Post.png"
    )
)
plt.show()

# =====================================
# 2. BOXPLOT PRE-TEST VS POST-TEST
# =====================================

plt.figure(figsize=(6,5))

sns.boxplot(
    data=data[["Pre_Test", "Post_Test"]]
)

plt.title("Perbandingan Distribusi Nilai")
plt.ylabel("Nilai")

plt.grid(True)
plt.savefig(
    os.path.join(
        GRAFIK_DIR,
        "Boxplot_Pre_Post.png"
    )
)
plt.show()

# =====================================
# 3. BAR CHART RATA-RATA NILAI
# =====================================

rata_rata = [
    pre.mean(),
    post.mean()
]

label = [
    "Pre-Test",
    "Post-Test"
]

plt.figure(figsize=(6,5))

plt.bar(label, rata_rata)

plt.title("Perbandingan Rata-rata Nilai")
plt.ylabel("Rata-rata Nilai")

for i, nilai in enumerate(rata_rata):
    plt.text(
        i,
        nilai,
        round(nilai,2),
        ha="center",
        va="bottom"
    )

plt.grid(axis="y")
plt.savefig(
    os.path.join(
        GRAFIK_DIR,
        "Bar_Chart_Rata_Rata_Nilai.png"
    )
)
plt.show()

# =====================================
# 4. LINE CHART PERKEMBANGAN PESERTA
# =====================================

plt.figure(figsize=(10,5))

plt.plot(
    data["Peserta"],
    data["Pre_Test"],
    marker="o",
    label="Pre-Test"
)

plt.plot(
    data["Peserta"],
    data["Post_Test"],
    marker="o",
    label="Post-Test"
)

plt.title("Perkembangan Nilai Setiap Peserta")

plt.xlabel("Peserta")
plt.ylabel("Nilai")

plt.legend()

plt.grid(True)

plt.xticks(rotation=45)
plt.savefig(
    os.path.join(
        GRAFIK_DIR,
        "Line_Chart_Perkembangan_Peserta.png"
    )
)
plt.show()