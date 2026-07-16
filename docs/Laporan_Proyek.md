# Laporan Proyek Sistem Manajemen Fitness Center Berbasis OOP

## 1. Latar Belakang

Fitness center memerlukan pengelolaan data yang rapi. Data member, trainer, paket latihan, jadwal, dan pembayaran sering saling berhubungan. Jika data dicatat secara manual, risiko kesalahan pencatatan meningkat. Sistem sederhana berbasis Python dapat membantu proses tersebut.

Proyek ini dibuat untuk menerapkan Object-Oriented Programming pada studi kasus fitness center. OOP digunakan karena struktur masalah memiliki banyak entitas yang saling berelasi. Setiap entitas dapat direpresentasikan sebagai class dengan atribut dan method yang sesuai.

## 2. Analisis Kebutuhan

Sistem membutuhkan fitur pengelolaan member, trainer, paket latihan, jadwal, dan pembayaran. Sistem juga membutuhkan pencarian data, filter jadwal, penyimpanan permanen, serta laporan pendapatan.

## 3. Perancangan Class

Class utama yang digunakan adalah `Person`, `Member`, `Trainer`, `PaketLatihan`, `Jadwal`, `Pembayaran`, `FitnessCenter`, `JsonStorage`, dan `ReportGenerator`.

`Person` digunakan sebagai parent class. `Member` dan `Trainer` menjadi class turunan. `FitnessCenter` menjadi pusat pengelolaan data. `JsonStorage` mengurus file JSON. `ReportGenerator` mengurus pembuatan laporan.

## 4. Implementasi OOP

Inheritance diterapkan pada `Member` dan `Trainer`. Encapsulation diterapkan melalui atribut private dan protected. Polymorphism diterapkan melalui method `get_role()` dan `get_info()`. Composition diterapkan pada `FitnessCenter`, `Jadwal`, dan `Pembayaran`.

## 5. Implementasi Fitur

Aplikasi berjalan melalui menu terminal. Pengguna dapat menambah, melihat, mencari, dan menghapus data. Pengguna juga dapat mengubah status member dan jadwal. Sistem menyimpan data ke JSON dan membuat laporan TXT serta CSV.

## 6. Pengujian

Pengujian dilakukan pada lima skenario. Skenario tersebut meliputi tambah data dasar, composition jadwal, pembayaran dan pendapatan, polymorphism, serta simpan muat data dan laporan.

## 7. Kesimpulan

Sistem berhasil menerapkan konsep OOP dalam studi kasus fitness center. Struktur class sudah memenuhi kebutuhan minimal proyek. Aplikasi dapat dijalankan di VS Code, menyimpan data, dan menghasilkan laporan sederhana.
