# TUBES LIDIA : Data Analytic Sederhana - Pemodelan Regresi Linear

## 1. Deskripsi Singkat
Repository ini memuat kode pemrograman Python untuk membangun model regresi linear menggunakan dataset berformat Excel. Selain menghasilkan persamaan regresi, program ini juga melakukan simulasi perhitungan prediksi variabel dependen Y berdasarkan data dummy dari variabel independen X.

## 2. Struktur File
* `data/dataset.xlsx` : File dataset utama yang digunakan untuk melatih model.
* `src/linear_regression.py` : Kode Python untuk memuat data, menghitung model regresi linear, dan melakukan prediksi.
* `requirements.txt` : Daftar pustaka Python yang dibutuhkan untuk menjalankan program.

## 3. Hasil dan Penjelasan Formula Regresi Linear

Setelah program dijalankan terhadap dataset, diperoleh model persamaan regresi linear sebagai berikut:

**Y = [b0] + [b1]X1 + [b2]X2**

### Interpretasi Parameter Model
1. **Intercept b0 sebesar [Nilai b0]:** Nilai ini menunjukkan prediksi dasar variabel dependen Y apabila seluruh variabel independen bernilai 0.
2. **Koefisien Variabel X1 sebesar [Nilai b1]:** Setiap kenaikan 1 satuan pada variabel X1 akan mengubah nilai Y sebesar [Nilai b1] satuan, dengan asumsi variabel independen lainnya tetap.
3. **Koefisien Variabel X2 sebesar [Nilai b2]:** Setiap kenaikan 1 satuan pada variabel X2 akan mengubah nilai Y sebesar [Nilai b2] satuan, dengan asumsi variabel independen lainnya tetap.
4. **Nilai R-squared sebesar [Nilai R2]:** Angka ini menunjukkan bahwa sebesar [Nilai R2 x 100]% variasi pada variabel dependen Y dapat dijelaskan oleh model regresi linear ini, sedangkan sisanya dipengaruhi oleh faktor lain di luar model.

## 4. Contoh Perhitungan Prediksi Menggunakan Data Dummy

Untuk menguji model yang telah terbentuk, dilakukan simulasi prediksi dengan menetapkan nilai dummy untuk masing-masing variabel independen, yaitu X1 = [Angka Dummy 1] dan X2 = [Angka Dummy 2].

Langkah perhitungannya adalah dengan memasukkan nilai dummy tersebut ke dalam persamaan regresi linear yang sudah diperoleh:

Y = [b0] + ([b1] x [Angka Dummy 1]) + ([b2] x [Angka Dummy 2])
Y = [b0] + [Hasil Kali 1] + [Hasil Kali 2]
**Y = [Hasil Akhir Prediksi Y]**

Berdasarkan perhitungan dari model regresi linear di atas, apabila variabel X1 bernilai [Angka Dummy 1] dan X2 bernilai [Angka Dummy 2], maka nilai variabel dependen Y diprediksi sebesar **[Hasil Akhir Prediksi Y]**.
