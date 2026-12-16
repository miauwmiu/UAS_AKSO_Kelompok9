"""Modul tugas proyek SO. Fungsi di file ini di-import oleh process worker."""
import hashlib
import random
from math import isqrt
import urllib.request


# ================= W1: unduh satu file =================
def unduh(i, port):
    """Unduh file ke-i dari server lokal, kembalikan hash SHA-256 isinya."""
    with urllib.request.urlopen(f"http://127.0.0.1:{port}/file/{i}", timeout=60) as resp:
        data = resp.read()
    return hashlib.sha256(data).hexdigest()


# ================= W2: olah satu gambar =================
def buat_gambar(i, seed, sisi):
    """ Gambar RGB sintetis yang deterministik: list baris berisi tuple (r, g, b)."""
    rng = random.Random(seed * 100_003 + i)
    cx, cy = rng.randrange(sisi), rng.randrange(sisi)
    skala = 255 / sisi
    gambar = []
    for y in range(sisi):
        baris = []
        for x in range(sisi):
            v = max(0, 255 - int((abs(x - cx) + abs(y - cy)) * skala))
            baris.append(((v + rng.randrange(48)) % 256,
                          (v // 2 + rng.randrange(48)) % 256,
                          (255 - v + rng.randrange(48)) % 256))
        gambar.append(baris)
    return gambar


def grayscale(gambar):
    """[TODO] Ubah gambar RGB menjadi grayscale (list baris berisi int 0-255).

    Pilih rumusnya sendiri, misalnya rata-rata (r + g + b) / 3 atau luminance
    0.299 r + 0.587 g + 0.114 b, lalu jelaskan pilihan itu di laporan.
    """
    # Luminance Rec.601 (0.299 r + 0.587 g + 0.114 b) dalam aritmetika bilangan bulat
    # agar hasilnya persis sama di semua varian dan semua mesin (tidak ada galat pembulatan float).
    # Maksimum: (299 + 587 + 114) * 255 // 1000 = 255, jadi hasil selalu 0-255.
    return [[(299 * r + 587 * g + 114 * b) // 1000 for (r, g, b) in baris] for baris in gambar]


def operasi_tambahan(gray):
    """[TODO] Satu operasi dari menu (blur 3x3, Sobel, median 3x3, ekualisasi histogram, atau usulan sendiri).

    Masukan dan keluaran: list baris berisi int 0-255 dengan ukuran sama.
    """
    # Deteksi tepi Sobel. Magnitudo = akar(Gx^2 + Gy^2), dihitung dengan isqrt (bilangan bulat),
    # lalu dipotong ke 0-255. Tepi gambar: replikasi piksel tepi (clamp), jadi piksel di luar
    # gambar dianggap sama dengan piksel tepi terdekat.
    n = len(gray)
    hasil = []
    for y in range(n):
        atas = gray[y - 1] if y > 0 else gray[0]
        tengah = gray[y]
        bawah = gray[y + 1] if y < n - 1 else gray[n - 1]
        baris = []
        for x in range(n):
            kiri = x - 1 if x > 0 else 0
            kanan = x + 1 if x < n - 1 else n - 1
            a, b, c = atas[kiri], atas[x], atas[kanan]
            d, f = tengah[kiri], tengah[kanan]
            g, h, i = bawah[kiri], bawah[x], bawah[kanan]
            gx = (c + 2 * f + i) - (a + 2 * d + g)
            gy = (g + 2 * h + i) - (a + 2 * b + c)
            m = isqrt(gx * gx + gy * gy)
            baris.append(255 if m > 255 else m)
        hasil.append(baris)
    return hasil


def threshold(gray, ambang):
    """[TODO] Ubah setiap piksel menjadi 0 atau 255 berdasarkan ambang."""
    # Piksel >= ambang menjadi 255 (putih), selain itu 0 (hitam).
    return [[255 if v >= ambang else 0 for v in baris] for baris in gray]


def olah_gambar(i, seed, sisi, ambang):
    """[DISEDIAKAN] Pipeline lengkap W2. Mengembalikan hash hasil agar keluaran antarvarian bisa dibandingkan."""
    g = grayscale(buat_gambar(i, seed, sisi))
    g = operasi_tambahan(g)
    biner = threshold(g, ambang)
    return hashlib.sha256(bytes(v for baris in biner for v in baris)).hexdigest()
