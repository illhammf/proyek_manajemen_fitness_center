# Sistem Manajemen Fitness Center Berbasis OOP

Proyek ini dibuat untuk tugas Bahasa Pemrograman Python berbasis Object-Oriented Programming.
Aplikasi berjalan di terminal VS Code dan menyimpan data menggunakan file JSON.

## Fitur Utama

1. Mengelola data member.
2. Mengelola data trainer.
3. Mengelola paket latihan.
4. Mengelola jadwal latihan.
5. Mengelola pembayaran.
6. Mencari data member, trainer, dan jadwal.
7. Membuat laporan ringkas ke file TXT dan CSV.
8. Menyimpan data secara permanen ke JSON.

## Cara Menjalankan di VS Code

Buka folder proyek ini, lalu jalankan:

```bash
python main.py
```

Pada Windows, jika perintah di atas tidak berjalan, gunakan:

```bash
py main.py
```

## Akun Demo

Aplikasi ini tidak memakai login agar fokus pada implementasi OOP. Data awal sudah tersedia di folder `data`.

## Cara Testing

```bash
python tests/test_fitness.py
```

## Struktur Folder

```text
app/
  models/      Class entitas utama
  services/    Class pengelola proses bisnis
  storage/     Penyimpanan JSON
  reports/     Pembuatan laporan
assets/        Poster proyek
data/          Data JSON
docs/          Laporan, manual book, slide, dan mapping OOP
output/        Output laporan aplikasi
tests/         Pengujian otomatis
main.py        Program utama
```

## Konsep OOP yang Digunakan

- Class: lebih dari 6 class.
- Object: setiap class dibuat objek dan digunakan.
- Inheritance: `Member` dan `Trainer` mewarisi `Person`.
- Encapsulation: atribut penting memakai private/protected dan diakses melalui getter-setter.
- Polymorphism: method `get_role()` dan `get_info()` dioverride pada class turunan.
- Composition: `FitnessCenter` memiliki koleksi objek `Member`, `Trainer`, `PaketLatihan`, `Jadwal`, dan `Pembayaran`.
- Constructor: setiap class memakai `__init__()`.
- Method: lebih dari 20 method relevan.
