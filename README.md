# Visualisasi Translasi dan Dilatasi Vektor 2D

## Deskripsi Proyek

Visualisasi Translasi dan Dilatasi Vektor 2D merupakan aplikasi pembelajaran berbasis web yang dikembangkan menggunakan Python dan Streamlit. Aplikasi ini bertujuan membantu pengguna memahami konsep transformasi geometri dua dimensi, khususnya translasi dan dilatasi.

Pengguna dapat memasukkan koordinat titik, menentukan parameter transformasi, serta melihat perubahan posisi dan ukuran objek melalui grafik Kartesius. Selain itu, aplikasi menyediakan tabel koordinat dan langkah perhitungan agar proses transformasi dapat dipahami dengan lebih mudah.

## 1. Konsep Matematika

Aplikasi ini menerapkan dua konsep utama dalam aljabar linear dan geometri, yaitu translasi dan dilatasi.

### A. Translasi

Translasi adalah transformasi yang memindahkan setiap titik berdasarkan suatu vektor perpindahan.

Rumus yang digunakan:

\[
\begin{bmatrix}
x'\\
y'
\end{bmatrix}
=
\begin{bmatrix}
x\\
y
\end{bmatrix}
+
\begin{bmatrix}
a\\
b
\end{bmatrix}
\]

Keterangan:

1. \(x,y\) merupakan koordinat titik awal.
2. \(a\) merupakan perpindahan pada sumbu X.
3. \(b\) merupakan perpindahan pada sumbu Y.
4. \(x',y'\) merupakan koordinat titik setelah translasi.

### B. Dilatasi

Dilatasi adalah transformasi yang mengubah ukuran objek berdasarkan faktor skala. Pada aplikasi ini, pusat dilatasi berada di titik O(0,0).

Rumus yang digunakan:

\[
\begin{bmatrix}
x'\\
y'
\end{bmatrix}
=
k
\begin{bmatrix}
x\\
y
\end{bmatrix}
\]

Keterangan:

1. \(x,y\) merupakan koordinat titik awal.
2. \(k\) merupakan faktor skala.
3. \(x',y'\) merupakan koordinat titik setelah dilatasi.

Pengaruh faktor skala terhadap objek:

1. Jika \(k > 1\), objek diperbesar.
2. Jika \(0 < k < 1\), objek diperkecil.
3. Jika \(k = 1\), objek tidak mengalami perubahan.
4. Jika \(k = 0\), seluruh titik berada di pusat O(0,0).
5. Jika \(k < 0\), objek mengalami perubahan ukuran dan berada pada arah berlawanan terhadap pusat dilatasi.

## 2. Teknologi yang Digunakan

Beberapa teknologi dan library yang digunakan dalam pengembangan aplikasi adalah sebagai berikut.

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama untuk mengembangkan aplikasi dan melakukan perhitungan. |
| Streamlit | Membuat antarmuka aplikasi berbasis web. |
| Matplotlib | Membuat visualisasi objek pada bidang Kartesius. |
| Pandas | Menyusun dan menampilkan hasil koordinat dalam bentuk tabel. |

## 3. Struktur Proyek

Struktur folder dan file utama dalam proyek ini adalah sebagai berikut.

```text
alin-main/
│
├── .devcontainer/
│   └── devcontainer.json
│
├── .streamlit/
│   └── config.toml
│
├── app.py
├── grafik.py
├── perhitungan.py
├── vektor.py
├── requirements.txt
├── README.md
└── .gitignore
```

Penjelasan file:

| Nama File | Fungsi |
|---|---|
| `app.py` | File utama untuk menjalankan aplikasi, mengatur antarmuka, menerima input, dan menampilkan hasil transformasi. |
| `vektor.py` | Berisi operasi dasar vektor, yaitu penjumlahan dua vektor dan perkalian vektor dengan skalar. |
| `perhitungan.py` | Berisi fungsi untuk menghitung translasi dan dilatasi menggunakan operasi dari `vektor.py`. |
| `grafik.py` | Mengatur pembuatan grafik objek awal dan hasil transformasi menggunakan Matplotlib. |
| `requirements.txt` | Berisi daftar library Python yang diperlukan untuk menjalankan aplikasi. |
| `.streamlit/config.toml` | Mengatur konfigurasi tampilan aplikasi Streamlit. |
| `.devcontainer/` | Berisi konfigurasi lingkungan pengembangan. |
| `.gitignore` | Menentukan file dan folder yang tidak disertakan dalam pengelolaan Git. |

## 4. Fitur Aplikasi

### A. Pemilihan Transformasi

Pengguna dapat memilih dua mode transformasi, yaitu translasi dan dilatasi.

### B. Pengaturan Parameter

Pengguna dapat mengatur parameter transformasi melalui slider atau kolom input angka.

Pada mode translasi, parameter yang dapat diatur adalah nilai a dan b. Pada mode dilatasi, parameter yang digunakan adalah faktor skala k.

Rentang slider yang tersedia adalah:

| Parameter | Rentang |
|---|---|
| a | -10 sampai 10 |
| b | -10 sampai 10 |
| k | -5 sampai 5 |

Input angka dapat digunakan untuk memasukkan nilai secara manual. Apabila nilai yang dimasukkan melebihi rentang slider, perhitungan tetap menggunakan nilai dari kolom input angka.

### C. Pengelolaan Titik

Pengguna dapat mengelola koordinat objek melalui beberapa fungsi berikut:

1. Mengubah koordinat X dan Y.
2. Menambahkan titik baru.
3. Menghapus titik tertentu.
4. Menghapus titik terakhir.
5. Mengembalikan kondisi aplikasi menggunakan tombol Reset.

### D. Contoh Objek Geometri

Aplikasi menyediakan beberapa contoh objek yang dapat digunakan untuk mencoba transformasi, yaitu:

1. Titik.
2. Ruas garis.
3. Segitiga.
4. Persegi.

Salah satu contoh objek yang tersedia adalah segitiga dengan koordinat A(1,1), B(5,1), dan C(3,4).

### E. Visualisasi Grafik

Hasil transformasi ditampilkan pada grafik Kartesius menggunakan Matplotlib. Objek awal dan objek hasil transformasi memiliki tampilan yang berbeda sehingga perubahan koordinat dapat diamati dengan mudah.

Visualisasi juga dilengkapi dengan:

1. Label koordinat pada setiap titik.
2. Panah perpindahan antara titik awal dan titik hasil.
3. Garis bantu dari pusat O(0,0) pada mode dilatasi.
4. Penyesuaian rentang sumbu grafik secara otomatis.

### F. Tabel Koordinat dan Langkah Perhitungan

Aplikasi menyediakan informasi hasil transformasi dalam dua tab.

**Tabel Koordinat**

Menampilkan koordinat awal, proses operasi yang digunakan, dan koordinat hasil transformasi.

**Langkah Perhitungan**

Menampilkan rumus dan tahapan perhitungan setiap titik berdasarkan parameter transformasi yang dipilih.

## 5. Persyaratan Sistem

Sebelum menjalankan aplikasi, pastikan perangkat sudah memiliki:

1. Python.
2. Pip sebagai pengelola paket Python.
3. Terminal atau Command Prompt.
4. Browser untuk mengakses aplikasi.

Library yang diperlukan tercantum dalam file `requirements.txt`, yaitu:

```text
streamlit
pandas
matplotlib
```

## 6. Instalasi dan Menjalankan Aplikasi

Ikuti langkah berikut untuk menjalankan aplikasi pada komputer.

### Langkah 1. Ekstrak Proyek

Ekstrak file proyek ke folder yang diinginkan.

### Langkah 2. Buka Folder Proyek

Buka folder `alin-main` menggunakan Visual Studio Code atau terminal.

Pastikan terminal berada pada folder yang sama dengan file `app.py`.

### Langkah 3. Membuat Virtual Environment

Langkah ini bersifat opsional, tetapi disarankan agar library proyek terpisah dari lingkungan Python lainnya.

Jalankan perintah berikut:

```bash
python -m venv venv
```

Aktifkan virtual environment.

Untuk Windows:

```bash
venv\Scripts\activate
```

Untuk Linux atau macOS:

```bash
source venv/bin/activate
```

### Langkah 4. Instalasi Library

Jalankan perintah berikut untuk memasang seluruh library yang dibutuhkan:

```bash
pip install -r requirements.txt
```

Tunggu hingga proses instalasi selesai.

### Langkah 5. Menjalankan Aplikasi

Jalankan aplikasi menggunakan perintah:

```bash
streamlit run app.py
```

Setelah berhasil dijalankan, Streamlit akan menampilkan alamat aplikasi pada terminal.

Buka alamat berikut melalui browser:

```text
http://localhost:8501
```

Aplikasi siap digunakan.

## 7. Cara Menggunakan Aplikasi

Berikut langkah penggunaan aplikasi:

1. Buka aplikasi melalui browser.
2. Pilih mode transformasi, yaitu Translasi atau Dilatasi.
3. Atur parameter transformasi menggunakan slider atau kolom input angka.
4. Ubah koordinat titik sesuai kebutuhan atau pilih contoh objek yang tersedia.
5. Amati perubahan objek pada grafik Kartesius.
6. Buka tab Tabel Koordinat untuk melihat hasil perhitungan.
7. Buka tab Langkah Perhitungan untuk melihat proses transformasi setiap titik.
8. Gunakan tombol Reset jika ingin mengembalikan kondisi aplikasi.

## 8. Contoh Penggunaan

Sebagai contoh, pengguna memilih objek segitiga dengan koordinat berikut:

| Titik | Koordinat Awal |
|---|---|
| A | (1,1) |
| B | (5,1) |
| C | (3,4) |

Kemudian pengguna memilih mode translasi dengan vektor perpindahan (3,2).

Perhitungan hasil translasi:

| Titik | Perhitungan | Koordinat Hasil |
|---|---|---|
| A | (1+3, 1+2) | (4,3) |
| B | (5+3, 1+2) | (8,3) |
| C | (3+3, 4+2) | (6,6) |

Setelah parameter dimasukkan, aplikasi menampilkan segitiga awal dan hasil translasi pada grafik Kartesius. Hasil koordinat juga dapat dilihat melalui tabel dan langkah perhitungan.

## 9. Catatan

1. Aplikasi berfokus pada transformasi vektor dua dimensi.
2. Pusat dilatasi yang digunakan adalah O(0,0).
3. Koordinat titik dan parameter transformasi menggunakan bilangan bulat.
4. Jumlah titik dapat diubah sesuai kebutuhan pengguna.
5. Perhitungan menggunakan operasi penjumlahan vektor dan perkalian skalar.
6. Koneksi internet diperlukan saat mengunduh library yang belum tersedia. Setelah seluruh library terpasang, aplikasi dapat dijalankan secara lokal tanpa koneksi internet.
