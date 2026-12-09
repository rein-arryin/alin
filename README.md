# Visualisasi Translasi & Dilatasi Vektor 2D

Aplikasi pembelajaran interaktif untuk **Translasi** dan **Dilatasi 2D** menggunakan **operasi vektor murni** (tanpa matriks dan tanpa NumPy):

1. **Translasi** — $\vec{p}' = \vec{p} + \vec{t} = (x + a,\; y + b)$
2. **Dilatasi (Pusat $O(0,0)$)** — $\vec{p}' = k \cdot \vec{p} = (k \cdot x,\; k \cdot y)$

## Struktur File
- `vektor.py` — Operasi dasar vektor 2D (`tambah_vektor`, `kali_skalar`).
- `perhitungan.py` — Fungsi `translasi` dan `dilatasi` berbasis vektor murni.
- `grafik.py` — Modul visualisasi bidang koordinat Kartesius 2D menggunakan Matplotlib (`buat_grafik`, rentang sumbu persegi adaptif, dan penempatan label otomatis).
- `app.py` — Aplikasi web interaktif berbasis **Streamlit** dengan tema Merah Putih.
- `.streamlit/config.toml` — Pengaturan tema light Merah Putih (`backgroundColor` putih, `primaryColor` merah).
- `requirements.txt` — Daftar paket Python (`streamlit`, `pandas`, `matplotlib`).

## Fitur Utama Aplikasi Web (`app.py`)
- **Mode Transformasi:** Pilih **Translasi** atau **Dilatasi**.
- **Slider & Input Manual:** Atur parameter `a`, `b` (slider `-10` s.d. `10`) maupun `k` (slider `-5` s.d. `5`) dengan slider atau ketik langsung angka bilangan bulat (`int`) yang saling tersinkronisasi.
- **Koordinat Titik Dinamis:** Titik `A(2, 3)` langsung tampil saat dibuka; ubah nilai `X`/`Y`, tambah titik baru lewat **+ Tambah Titik**, hapus titik tertentu, atau pilih contoh cepat (**Titik**, **Garis**, **Segitiga**, **Persegi**).
- **Visualisasi Langsung:** Grafik Kartesius skala 1:1 dengan rentang sumbu adaptif agar titik dan label tidak terpotong, disertai opsi panah perpindahan (`P → P'`) dan garis proyeksi dari `O(0,0)` pada mode Dilatasi.
- **Tabel & Langkah Perhitungan:** Tab **Tabel Koordinat** dan tab **Langkah Perhitungan** yang merinci rumus, arti parameter, serta substitusi langkah demi langkah untuk setiap titik.

## Cara Menjalankan

### 1. Menggunakan Python & `pip`
```bash
pip install -r requirements.txt
streamlit run app.py
```

### 2. Versi GUI Desktop Matplotlib (Opsional)
```bash
python visualisasi_translasi.py
```
