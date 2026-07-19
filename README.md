# Tugas Final Statistika

## Penerapan Metode Paired Sample T-Test dan One-Way ANOVA Menggunakan Python untuk Mendukung Pengambilan Keputusan Berbasis Data

## Deskripsi

Repository ini berisi tugas akhir mata kuliah Statistika yang disusun menggunakan bahasa pemrograman Python. Analisis dilakukan terhadap dua studi kasus menggunakan metode statistik inferensial, yaitu **Paired Sample T-Test** dan **One-Way ANOVA**, serta dilengkapi dengan visualisasi data dan hasil analisis.

---

## Struktur Folder

```
Tugas Final Statistika
│
├── Studi Kasus A
│   ├── Data
│   ├── Program
│   ├── Grafik
│   └── Hasil analisis
│
├── Studi Kasus B
│   ├── Data
│   ├── Program
│   ├── Grafik
│   └── Hasil analisis
│
├── Jurnal
│
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Studi Kasus A

### Analisis Efektivitas Pelatihan Menggunakan Metode Paired Sample T-Test

**Tujuan**

Menganalisis apakah terdapat perbedaan yang signifikan antara nilai Pre-Test dan Post-Test peserta setelah mengikuti pelatihan.

**Metode**

- Paired Sample T-Test

**Output**

- Statistik deskriptif
- Hasil Paired T-Test
- Histogram
- Boxplot
- Bar Chart
- Line Chart
- File hasil analisis (.txt, .csv, .xlsx)

---

## Studi Kasus B

### Analisis Perbandingan Performa Database Menggunakan One-Way ANOVA

**Tujuan**

Membandingkan performa tiga database untuk mengetahui apakah terdapat perbedaan performa yang signifikan.

**Database yang digunakan**

- MongoDB
- PostgreSQL
- MySQL

**Metode**

- One-Way ANOVA

**Output**

- Statistik deskriptif
- Hasil One-Way ANOVA
- Boxplot
- Bar Chart
- File hasil analisis (.csv, .xlsx)

---

## Library Python

- pandas
- numpy
- matplotlib
- seaborn
- scipy
- openpyxl

---

## Cara Menjalankan Program

### 1. Install library

```bash
pip install -r requirements.txt
```

### 2. Jalankan Studi Kasus A

```bash
python "Studi Kasus A/Program/paired_ttest.py"
```

### 3. Jalankan Studi Kasus B

```bash
python "Studi Kasus B/Program/one_way_anova.py"
```

---

## Penulis

**Nama:** Rikardus Demon

**Program Studi:** Ilmu Komputer

**Universitas:** Universitas Pancasakti Makassar

**Mata Kuliah:** Statistika

**Tahun:** 2026