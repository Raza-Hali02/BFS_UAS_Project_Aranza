## Dependensi

1. Dependensi eksternal: `streamlit` (termasuk `streamlit.components.v1`).
2. Pustaka standar Python 3.x (bawaan, tidak perlu diinstal via pip): `collections.deque`, `random`, dan `time`.
3. Modul lokal proyek: `bfs_grid` (`MODES`, `bfs_shortest_path`, `generate_grid`, `validate_points`).

## Instalasi

1. Pastikan `app.py` dan `bfs_grid.py` berada di direktori yang sama.
2. Instal dependensi eksternal dengan perintah:

```bash
pip install streamlit
```

## Cara Menjalankan

1. Buka terminal atau Command Prompt pada folder proyek. Bisa juga membuka folder dengan vscode

2. Jalankan perintah:

```bash
streamlit run app.py
```

3. Buka alamat lokal yang muncul di terminal (umumnya `http://localhost:8501`).

## Cara Menggunakan

1. Atur ukuran grid pada **Jumlah Baris (>= 10)** dan **Jumlah Kolom (>= 10)** di bagian **Pengaturan Skenario**.
2. Pilih salah satu dari 4 mode pada **Mode Konten Grid**:
   1. **Rintangan Acak, Titik Manual** — Atur **Seed Acak** (atau klik **Acak Seed**), pilih titik secara langsung pada grid menggunakan **Set Start** dan **Set Goal** (menampilkan badge `Start (S)` dan `Goal (G)`), lalu atur **Kepadatan Rintangan Acak** menggunakan slider.
   2. **Semua Acak** — Atur **Seed Acak** (atau klik **Acak Seed**) dan sesuaikan **Kepadatan Rintangan Acak** menggunakan slider untuk mengacak posisi rintangan beserta titik `Start` dan `Goal`.
   3. **Semua Manual** — Pilih titik langsung pada grid menggunakan **Set Start**, **Set Goal**, dan **Set Rintangan**, serta lihat atau atur daftar **Koordinat Rintangan Tersimpan (baris,kolom)**.
   4. **Jumlah Rintangan Ditentukan, Posisi Acak (Titik Manual)** — Atur **Seed Acak** (atau klik **Acak Seed**), pilih titik secara langsung pada grid menggunakan **Set Start** dan **Set Goal**, lalu tentukan jumlah pasti rintangan pada **Jumlah Rintangan**.
3. Klik **Jalankan BFS** untuk memulai pencarian rute terpendek dan melihat **Visualisasi & Hasil Pencarian** (legenda warna, grid, **Jumlah Langkah**, **Simpul Dikunjungi**, **Waktu Eksekusi**, ringkasan hasil, serta **Detail Koordinat Rute Terpendek** bila tersedia).
4. Klik **Reset Simulasi** untuk mengatur ulang simulasi.