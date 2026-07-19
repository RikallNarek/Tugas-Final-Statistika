import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import f_oneway

# ==========================
# LOKASI FOLDER
# ==========================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_FILE = os.path.join(
    BASE_DIR,
    "../Data/Database_ANOVA.csv"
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

data = pd.read_csv(DATA_FILE, sep=";")
print(data)

mongodb = data["MongoDB"]
postgresql = data["PostSQL"]
mysql = data["MySQL"]

print("\nData MongoDB")
print(mongodb)

print("\nData PostgreSQL")
print(postgresql)

print("\nData MySQL")
print(mysql)

# ==========================
# TABEL STATISTIK DESKRIPTIF
# ==========================

statistik = pd.DataFrame({

    "Database": [
        "MongoDB",
        "PostgreSQL",
        "MySQL"
    ],

    "Mean": [
        mongodb.mean(),
        postgresql.mean(),
        mysql.mean()
    ],

    "Median": [
        mongodb.median(),
        postgresql.median(),
        mysql.median()
    ],

    "Standar Deviasi": [
        mongodb.std(),
        postgresql.std(),
        mysql.std()
    ],

    "Minimum": [
        mongodb.min(),
        postgresql.min(),
        mysql.min()
    ],

    "Maksimum": [
        mongodb.max(),
        postgresql.max(),
        mysql.max()
    ]

})

print("\n========== TABEL STATISTIK DESKRIPTIF ==========")

print(statistik)

# ==========================
# ONE-WAY ANOVA
# ==========================

print("\n========== HASIL ONE-WAY ANOVA ==========")

f_stat, p_value = f_oneway(
    mongodb,
    postgresql,
    mysql
)

print("F-Statistic :", round(f_stat, 4))
print("P-Value     :", round(p_value, 6))

# ==========================
# TABEL HASIL UJI ONE-WAY ANOVA
# ==========================

tabel_anova = pd.DataFrame({

    "Keterangan": [
        "Metode Pengujian",
        "Jumlah Database",
        "Jumlah Percobaan",
        "F-Statistic",
        "P-Value",
        "Tingkat Signifikansi (α)"
    ],

    "Hasil": [
        "One-Way ANOVA",
        len(data.columns) - 1,
        f"{len(mongodb)} kali per database",
        round(f_stat, 4),
        f"{p_value:.6f}",
        "0.05"
    ]

})

print("\n========== TABEL HASIL UJI ONE-WAY ANOVA ==========")
print(tabel_anova)

# ==========================
# KEPUTUSAN ANOVA
# ==========================

alpha = 0.05

if p_value < alpha:
    kesimpulan = "Terdapat perbedaan performa yang signifikan antar database"
else:
    kesimpulan = "Tidak terdapat perbedaan performa yang signifikan antar database"

print("\nKesimpulan :")
print(kesimpulan)

# ==========================
# SIMPAN HASIL ANOVA
# ==========================

hasil_anova = pd.DataFrame({

    "Metode Uji" : ["One-Way ANOVA"],

    "F-Statistic" : [round(f_stat,4)],

    "P-Value" : [round(p_value,6)],

    "Alpha" : [alpha],

    "Kesimpulan" : [kesimpulan]

})
pd.set_option("display.max_columns", None)
pd.set_option("display.max_colwidth", None)
pd.set_option("display.width", 1000)


print("\nTabel Hasil ANOVA")
print(hasil_anova)

# ==========================
# SIMPAN TABEL HASIL UJI ONE-WAY ANOVA
# ==========================

file_tabel_excel = os.path.join(
    ANALISIS_DIR,
    "Tabel_Hasil_Uji_OneWay_ANOVA.xlsx"
)

tabel_anova.to_excel(
    file_tabel_excel,
    index=False
)

file_tabel_csv = os.path.join(
    ANALISIS_DIR,
    "Tabel_Hasil_Uji_OneWay_ANOVA.csv"
)

tabel_anova.to_csv(
    file_tabel_csv,
    index=False,
    sep=";"
)

print("\nTabel Hasil Uji One-Way ANOVA berhasil disimpan.")

# Simpan CSV

file_anova = os.path.join(
    ANALISIS_DIR,
    "Hasil_ANOVA.csv"
)

# Simpan CSV

file_anova = os.path.join(
    ANALISIS_DIR,
    "Hasil_ANOVA.csv"
)

hasil_anova.to_csv(
    file_anova,
    index=False,
    sep=";"
)

# Simpan Excel

file_excel = os.path.join(
    ANALISIS_DIR,
    "Hasil_ANOVA.xlsx"
)

hasil_anova.to_excel(
    file_excel,
    index=False
)
print("\nFile Excel berhasil dibuat:")
print(file_excel)

# ==========================
# GRAFIK RATA-RATA DATABASE
# ==========================

mean_database = pd.DataFrame({

    "Database": [
        "MongoDB",
        "PostgreSQL",
        "MySQL"
    ],

    "Mean": [
        mongodb.mean(),
        postgresql.mean(),
        mysql.mean()
    ]
})
print("\nRata-rata Database")
print(mean_database)

plt.figure(figsize=(8,5))

sns.barplot(
    data=mean_database,
    x="Database",
    y="Mean"
)

plt.title("Perbandingan Rata-rata Performa Database")

plt.xlabel("Database")

plt.ylabel("Nilai Rata-rata")

plt.savefig(
    os.path.join(
        GRAFIK_DIR,
        "Perbandingan_Mean_Database.png"
    ),
    bbox_inches="tight"
)

plt.show()

# ==========================
# BOXPLOT DATABASE
# ==========================

data_boxplot = pd.DataFrame({

    "MongoDB": mongodb,

    "PostgreSQL": postgresql,

    "MySQL": mysql

})

plt.figure(figsize=(8,5))

sns.boxplot(
    data=data_boxplot
)

plt.title("Distribusi Performa Database")

plt.ylabel("Nilai Performa")

plt.savefig(
    os.path.join(
        GRAFIK_DIR,
        "Boxplot_Database.png"
    ),
    bbox_inches="tight"
)

plt.show()

# ==========================
# SIMPAN STATISTIK DESKRIPTIF
# ==========================

file_statistik = os.path.join(
    ANALISIS_DIR,
    "Statistik_Deskriptif.xlsx"
)

statistik.to_excel(
    file_statistik,
    index=False
)

print("\nFile Statistik Deskriptif berhasil dibuat:")
print(file_statistik)

# ==========================
# SIMPAN STATISTIK CSV
# ==========================

file_statistik_csv = os.path.join(
    ANALISIS_DIR,
    "Statistik_Deskriptif.csv"
)

statistik.to_csv(
    file_statistik_csv,
    index=False,
    sep=";"
)

print("File Statistik CSV berhasil dibuat:")
print(file_statistik_csv)