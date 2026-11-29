# Tubes LIDIA : Data Analytic Sederhana - Pemodelan Regresi Linear

## 1. Deskripsi Singkat
Repository ini memuat kode pemrograman Python untuk membangun model regresi linear menggunakan dataset `DATA.xlsx` (sheet `Analisis Korelasi`), yang menganalisis hubungan antara aktivitas **Muat Barang di Pelabuhan Dumai ** sebagai variabel independen (X) dan **Produksi Minyak Mentah & Kondensat Provinsi Riau per Tahun** sebagai variabel dependen (Y) pada periode 2016-2025.

## 2. Struktur File
* `DATA.xlsx` : Dataset utama berisi data produksi minyak Provinsi Riau dan data bongkar-muat Pelabuhan Dumai (2016-2025).
* `src/linear_regression.py` : Kode Python untuk memuat data, menghitung parameter regresi linear, dan melakukan simulasi prediksi.
* `requirements.txt` : Daftar pustaka Python yang digunakan (`pandas`, `scikit-learn`, `openpyxl`, `numpy`).

## 3. Hasil dan Penjelasan Formula Regresi Linear

Setelah kode dijalankan terhadap dataset pada sheet `Analisis Korelasi`, diperoleh persamaan regresi linear sebagai berikut:

**Y = 42.0823 + 0.5316X**

### Interpretasi Parameter Model
1. **Intercept b0 sebesar 42.0823:** Nilai ini menunjukkan bahwa secara teoritis, apabila volume muat di Pelabuhan Dumai (X) bernilai 0 ratus ton, maka produksi minyak Provinsi Riau (Y) diprediksi berada pada nilai dasar sebesar 42.0823 juta barel.
2. **Slope b1 sebesar 0.5316:** Tanda positif menunjukkan hubungan searah antara variabel X dan Y. Setiap kenaikan volume muat sebesar 1 ratus ton (100 ton) di Pelabuhan Dumai diikuti oleh kenaikan produksi minyak Provinsi Riau sebesar 0.5316 juta barel.
3. **Nilai R-squared sebesar 0.8541:** Angka ini menunjukkan bahwa sebesar 85.41% variasi pada data produksi minyak Provinsi Riau dapat dijelaskan oleh variabel volume muat Pelabuhan Dumai melalui model regresi linear ini, sedangkan sisanya sebesar 14.59% dipengaruhi oleh faktor lain di luar model.

## 4. Contoh Perhitungan Prediksi Menggunakan Data Dummy

Untuk menguji persamaan regresi yang telah terbentuk, dilakukan simulasi prediksi dengan menetapkan nilai dummy untuk variabel independen (volume muat Pelabuhan Dumai) sebesar **X = 80 ratus ton** (atau 8.000 ton).

Langkah perhitungannya adalah dengan memasukkan nilai dummy tersebut ke dalam persamaan regresi linear:

Y = 42.0823 + (0.5316 x 80)
Y = 42.0823 + 42.5244
**Y = 84.6068**

Berdasarkan perhitungan dari model regresi linear di atas, apabila volume muat di Pelabuhan Dumai bernilai 80 ratus ton, maka produksi minyak mentah dan kondensat di Provinsi Riau diprediksi sebesar **84.6068 juta barel**.
