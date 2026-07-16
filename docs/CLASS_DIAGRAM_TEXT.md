# Class Diagram Tekstual

```text
Person (ABC)
  + get_person_id()
  + get_nama()
  + set_nama()
  + get_role()
  + get_info()

Member extends Person
  - tanggal_daftar
  - status
  + aktifkan()
  + nonaktifkan()
  + get_role()
  + get_info()

Trainer extends Person
  - spesialisasi
  - tarif_per_sesi
  + get_spesialisasi()
  + set_tarif_per_sesi()
  + get_role()
  + get_info()

PaketLatihan
  - paket_id
  - nama_paket
  - durasi_hari
  - harga
  - fasilitas

Jadwal
  - jadwal_id
  - member: Member
  - trainer: Trainer
  - paket: PaketLatihan

Pembayaran
  - pembayaran_id
  - member: Member
  - paket: PaketLatihan

FitnessCenter
  - members: list[Member]
  - trainers: list[Trainer]
  - pakets: list[PaketLatihan]
  - jadwals: list[Jadwal]
  - pembayarans: list[Pembayaran]
```
