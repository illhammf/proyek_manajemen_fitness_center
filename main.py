from app.models.member import Member
from app.models.trainer import Trainer
from app.models.paket_latihan import PaketLatihan
from app.models.jadwal import Jadwal
from app.models.pembayaran import Pembayaran
from app.services.fitness_center import FitnessCenter
from app.reports.report_generator import ReportGenerator


def input_int(pesan: str) -> int:
    """Fungsi bantu agar input angka tidak langsung membuat program error."""
    while True:
        try:
            return int(input(pesan))
        
        except ValueError:
            print("Input harus berupa angka.")


def tampilkan_list(judul: str, data: list) -> None:
    print(f"\n=== {judul} ===")
    if not data:
        print("Data masih kosong.")
        return
    for item in data:
        print(item.get_info())


def menu_member(fc: FitnessCenter) -> None:
    while True:
        print("\n--- MENU MEMBER ---")
        print("1. Lihat member")
        print("2. Tambah member")
        print("3. Cari member")
        print("4. Ubah status member")
        print("5. Hapus member")
        print("0. Kembali")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            tampilkan_list("Data Member", fc.get_members())
        elif pilih == "2":
            member = Member(
                input("ID member: "),
                input("Nama: "),
                input("Telepon: "),
                input("Alamat: "),
                input("Tanggal daftar YYYY-MM-DD: "),
            )
            fc.tambah_member(member)
            fc.simpan_data()
            print("Member berhasil ditambahkan.")
        elif pilih == "3":
            hasil = fc.cari_member_by_nama(input("Masukkan nama: "))
            tampilkan_list("Hasil Pencarian Member", hasil)
        elif pilih == "4":
            member = fc.cari_member_by_id(input("ID member: "))
            if member:
                status = input("Status baru Aktif/Nonaktif: ")
                member.set_status(status)
                fc.simpan_data()
                print("Status member berhasil diubah.")
            else:
                print("Member tidak ditemukan.")
        elif pilih == "5":
            if fc.hapus_member(input("ID member: ")):
                fc.simpan_data()
                print("Member berhasil dihapus.")
            else:
                print("Member tidak ditemukan.")
        elif pilih == "0":
            break
        else:
            print("Menu tidak valid.")


def menu_trainer(fc: FitnessCenter) -> None:
    while True:
        print("\n--- MENU TRAINER ---")
        print("1. Lihat trainer")
        print("2. Tambah trainer")
        print("3. Cari trainer berdasarkan spesialisasi")
        print("4. Hapus trainer")
        print("0. Kembali")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            tampilkan_list("Data Trainer", fc.get_trainers())
        elif pilih == "2":
            trainer = Trainer(
                input("ID trainer: "),
                input("Nama: "),
                input("Telepon: "),
                input("Alamat: "),
                input("Spesialisasi: "),
                input_int("Tarif per sesi: "),
            )
            fc.tambah_trainer(trainer)
            fc.simpan_data()
            print("Trainer berhasil ditambahkan.")
        elif pilih == "3":
            hasil = fc.cari_trainer_by_spesialisasi(input("Spesialisasi: "))
            tampilkan_list("Hasil Pencarian Trainer", hasil)
        elif pilih == "4":
            if fc.hapus_trainer(input("ID trainer: ")):
                fc.simpan_data()
                print("Trainer berhasil dihapus.")
            else:
                print("Trainer tidak ditemukan.")
        elif pilih == "0":
            break
        else:
            print("Menu tidak valid.")


def menu_paket(fc: FitnessCenter) -> None:
    while True:
        print("\n--- MENU PAKET LATIHAN ---")
        print("1. Lihat paket")
        print("2. Tambah paket")
        print("3. Hitung harga diskon")
        print("0. Kembali")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            tampilkan_list("Data Paket", fc.get_pakets())
        elif pilih == "2":
            fasilitas = input("Fasilitas pisahkan dengan koma: ").split(",")
            paket = PaketLatihan(
                input("ID paket: "),
                input("Nama paket: "),
                input_int("Durasi hari: "),
                input_int("Harga: "),
                [item.strip() for item in fasilitas if item.strip()],
            )
            fc.tambah_paket(paket)
            fc.simpan_data()
            print("Paket berhasil ditambahkan.")
        elif pilih == "3":
            paket = fc.cari_paket_by_id(input("ID paket: "))
            if paket:
                diskon = float(input("Diskon persen: "))
                print(f"Harga setelah diskon: Rp{paket.hitung_diskon(diskon):,}")
            else:
                print("Paket tidak ditemukan.")
        elif pilih == "0":
            break
        else:
            print("Menu tidak valid.")


def menu_jadwal(fc: FitnessCenter) -> None:
    while True:
        print("\n--- MENU JADWAL ---")
        print("1. Lihat jadwal")
        print("2. Tambah jadwal")
        print("3. Ubah status jadwal")
        print("4. Filter jadwal berdasarkan status")
        print("0. Kembali")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            tampilkan_list("Data Jadwal", fc.get_jadwals())
        elif pilih == "2":
            member = fc.cari_member_by_id(input("ID member: "))
            trainer = fc.cari_trainer_by_id(input("ID trainer: "))
            paket = fc.cari_paket_by_id(input("ID paket: "))
            if member and trainer and paket:
                jadwal = Jadwal(
                    input("ID jadwal: "),
                    member,
                    trainer,
                    paket,
                    input("Tanggal YYYY-MM-DD: "),
                    input("Jam HH:MM: "),
                )
                fc.tambah_jadwal(jadwal)
                fc.simpan_data()
                print("Jadwal berhasil ditambahkan.")
            else:
                print("Member, trainer, atau paket tidak ditemukan.")
        elif pilih == "3":
            jadwal = fc.cari_jadwal_by_id(input("ID jadwal: "))
            if jadwal:
                jadwal.ubah_status(input("Status Terjadwal/Selesai/Batal: "))
                fc.simpan_data()
                print("Status jadwal berhasil diubah.")
            else:
                print("Jadwal tidak ditemukan.")
        elif pilih == "4":
            hasil = fc.filter_jadwal_by_status(input("Status: "))
            tampilkan_list("Hasil Filter Jadwal", hasil)
        elif pilih == "0":
            break
        else:
            print("Menu tidak valid.")


def menu_pembayaran(fc: FitnessCenter) -> None:
    while True:
        print("\n--- MENU PEMBAYARAN ---")
        print("1. Lihat pembayaran")
        print("2. Tambah pembayaran")
        print("3. Total pendapatan")
        print("0. Kembali")
        pilih = input("Pilih menu: ")

        if pilih == "1":
            tampilkan_list("Data Pembayaran", fc.get_pembayarans())
        elif pilih == "2":
            member = fc.cari_member_by_id(input("ID member: "))
            paket = fc.cari_paket_by_id(input("ID paket: "))
            if member and paket:
                pembayaran = Pembayaran(
                    input("ID pembayaran: "),
                    member,
                    paket,
                    input("Tanggal bayar YYYY-MM-DD: "),
                    input("Metode: "),
                    input_int("Jumlah bayar: "),
                    input("Status Lunas/Belum Lunas: "),
                )
                fc.tambah_pembayaran(pembayaran)
                fc.simpan_data()
                print("Pembayaran berhasil ditambahkan.")
            else:
                print("Member atau paket tidak ditemukan.")
        elif pilih == "3":
            print(f"Total pendapatan lunas: Rp{fc.hitung_total_pendapatan():,}")
        elif pilih == "0":
            break
        else:
            print("Menu tidak valid.")


def main() -> None:
    fc = FitnessCenter("FitLife Center")
    fc.muat_data()
    fc.isi_data_awal()
    fc.simpan_data()
    laporan = ReportGenerator()

    while True:
        print("\n====== SISTEM MANAJEMEN FITNESS CENTER ======")
        print("1. Kelola member")
        print("2. Kelola trainer")
        print("3. Kelola paket latihan")
        print("4. Kelola jadwal")
        print("5. Kelola pembayaran")
        print("6. Tampilkan semua orang (polymorphism)")
        print("7. Buat laporan TXT dan CSV")
        print("0. Keluar")
        pilih = input("Pilih menu: ")

        try:
            if pilih == "1":
                menu_member(fc)
            elif pilih == "2":
                menu_trainer(fc)
            elif pilih == "3":
                menu_paket(fc)
            elif pilih == "4":
                menu_jadwal(fc)
            elif pilih == "5":
                menu_pembayaran(fc)
            elif pilih == "6":
                print("\nContoh polymorphism: objek Member dan Trainer dipanggil dengan method yang sama.")
                for info in fc.tampilkan_semua_orang():
                    print(info)
            elif pilih == "7":
                path_txt = laporan.buat_laporan_txt(fc)
                path_csv = laporan.buat_laporan_csv(fc)
                print(f"Laporan TXT dibuat: {path_txt}")
                print(f"Laporan CSV dibuat: {path_csv}")
            elif pilih == "0":
                print("Program selesai. Data sudah disimpan.")
                break
            else:
                print("Menu tidak valid.")
        except ValueError as error:
            print(f"Terjadi kesalahan input: {error}")


if __name__ == "__main__":
    main()
