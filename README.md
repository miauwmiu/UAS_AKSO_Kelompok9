# UAS AKSO — Kelompok 9, Studi Kasus C

**Analisis Kinerja Thread, Process, dan Async: Lebih Banyak Worker, Lebih Cepat?**
Mata kuliah Arsitektur Komputer dan Sistem Operasi, Prodi S1 Sains Data, Universitas Negeri Surabaya.

## Anggota
| Nama | NIM |
| --- | --- |
| Satya Hanindito Tri Atmaja | 26031554065 |
| Lintang Kirana | 26031554099 |
| Naura Kamilatun Nisa' | 26031554141 |

## Isi folder
| Berkas | Keterangan |
| --- | --- |
| `Proyek_AKSO_kelompok_9.ipynb` | Notebook eksperimen beserta output dan grafiknya |
| `Laporan Akso Kelompok 9.pdf` | Laporan Hasil eksperimen |
| `Dockerfile` | Lingkungan untuk menjalankan ulang notebook |
| `requirements.txt` | Daftar library |
| `README.md` | Panduan ini |


Saat notebook dijalankan, berkas berikut dibuat otomatis di folder kerja: `konfig_kelompok.json`, `hipotesis.json`, `tugas.py`, `server_lokal.py`, `pemantau_lokal.py`, `hasil_mentah.csv`, `referensi_<id>.json`, dan grafik `grafik1_speedup.png`, `grafik2_cpu_per_core.png`, `grafik3_context_switch.png`.

## Ringkasan eksperimen
- **W1 (I/O-bound):** mengunduh 541 berkas (32–128 KB, jeda server 64–256 ms) dari server HTTP lokal.
- **W2 (CPU-bound):** mengolah 225 gambar 96 × 96 piksel dengan loop Python murni (grayscale, Sobel, threshold 128).
- **Varian:** V1 sekuensial, V2 threading, V3 multiprocessing, V4 asyncio (V4a coroutine biasa dan V4b dengan process pool untuk W2).
- **Worker:** 1, 2, 4, 8, 16, 32, 64. **Ulangan:** 10 per konfigurasi (510 pengukuran). **Seed:** 9541. **Metode start process:** `spawn`.
- **Metrik:** waktu, speedup, context switch (voluntary dan nonvoluntary), RSS puncak, dan pemakaian CPU per core.

## Cara menjalankan

### Opsi 1: Google Colab
1. Unggah notebook ke Colab (runtime CPU biasa, tanpa GPU).
2. Pilih *Runtime → Run all*. Sel pertama memasang library lewat `pip`.
3. Eksperimen penuh memakan waktu sekitar 2 jam. Jangan memakai mesin untuk pekerjaan lain selama berjalan. Eksperimen dapat dilanjutkan: pengukuran yang sudah ada di `hasil_mentah.csv` akan dilewati.

### Opsi 2: Docker (laptop)
Notebook hanya berjalan di Linux, sehingga di Windows atau macOS gunakan Docker.

```bash
docker build -t akso-kel9 .
docker run -p 8888:8888 akso-kel9
```

Buka alamat dengan token yang tampil di terminal (`http://127.0.0.1:8888/lab?token=...`), lalu jalankan notebook dari awal. Agar berkas hasil tersimpan di laptop, jalankan dari folder ini dengan:

```bash
docker run -p 8888:8888 -v "$(pwd):/app" akso-kel9
```

### Opsi 3: Python lokal (Linux atau WSL2)
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

## Mengubah parameter
Semua parameter ada di sel `KONFIG` pada Bagian 1 notebook (jumlah berkas dan gambar, rentang jeda, ukuran, daftar worker, jumlah ulangan, metode start). Ubah nilainya, jalankan ulang Bagian 0–6 lalu Bagian 7 (eksperimen) dan Bagian 8 (analisis). `seed` harus tetap berbentuk `9 * 1000 + (0–999)`. Untuk uji coba cepat, set `mode_uji_cepat` ke `True`; hasilnya tidak untuk laporan akhir.

## Lingkungan eksperimen (Google Colab)
Python 3.13.18, Ubuntu 24.04.5 LTS (Linux 6.6.159+, glibc 2.39), AMD EPYC 7B12 (1 core fisik, 2 thread), cache L1d/L1i 32 KiB, L2 512 KiB, L3 16 MiB, RAM 13,6 GB.

## Catatan
- Server lokal dan process pemantau berbagi CPU dengan program yang diukur.
- Hasil yang dilaporkan adalah median dari 10 ulangan; hasil di mesin lain akan berbeda terutama pada W2 karena bergantung pada jumlah core.
- Penggunaan alat bantu AI dijelaskan di Lampiran C laporan.
