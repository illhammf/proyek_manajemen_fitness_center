# Mapping Konsep OOP

## 1. Class

Class utama yang dibuat:

1. `Person`
2. `Member`
3. `Trainer`
4. `PaketLatihan`
5. `Jadwal`
6. `Pembayaran`
7. `FitnessCenter`
8. `JsonStorage`
9. `ReportGenerator`

## 2. Object

Objek dibuat pada `main.py`, `tests/test_fitness.py`, dan method `isi_data_awal()`.
Contoh objek: `Member("M001", ...)`, `Trainer("T001", ...)`, dan `PaketLatihan("P001", ...)`.

## 3. Inheritance

`Member` dan `Trainer` mewarisi class abstrak `Person`.

## 4. Encapsulation

Atribut private menggunakan dua underscore, misalnya `__status`, `__harga`, `__jadwal_id`, dan `__pembayaran_id`.
Atribut diakses melalui getter dan setter.

## 5. Polymorphism

Method `get_role()` dan `get_info()` dioverride pada `Member` dan `Trainer`.
Method `tampilkan_semua_orang()` memanggil method yang sama pada objek berbeda.

## 6. Composition

`FitnessCenter` memiliki daftar objek `Member`, `Trainer`, `PaketLatihan`, `Jadwal`, dan `Pembayaran`.
`Jadwal` memiliki objek `Member`, `Trainer`, dan `PaketLatihan`.
`Pembayaran` memiliki objek `Member` dan `PaketLatihan`.

## 7. Constructor

Setiap class menggunakan `__init__()`.

## 8. Method

Jumlah method lebih dari 20. Contohnya `tambah_member()`, `cari_member_by_id()`, `hapus_member()`, `hitung_total_pendapatan()`, `simpan_data()`, dan `muat_data()`.
