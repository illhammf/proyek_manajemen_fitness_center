import tempfile
from pathlib import Path
import sys

# Agar test dapat mengimpor package app ketika dijalankan dari folder utama proyek.
sys.path.append(str(Path(__file__).resolve().parents[1]))

from app.models.member import Member
from app.models.trainer import Trainer
from app.models.paket_latihan import PaketLatihan
from app.models.jadwal import Jadwal
from app.models.pembayaran import Pembayaran
from app.services.fitness_center import FitnessCenter
from app.storage.json_storage import JsonStorage
from app.reports.report_generator import ReportGenerator


def test_tambah_data_dasar():
    fc = FitnessCenter("Test Center")
    member = Member("M100", "Budi", "081", "Tangerang", "2026-07-01")
    trainer = Trainer("T100", "Dina", "082", "Jakarta", "Cardio", 50000)
    paket = PaketLatihan("P100", "Harian", 1, 30000, ["Gym area"])

    fc.tambah_member(member)
    fc.tambah_trainer(trainer)
    fc.tambah_paket(paket)

    assert len(fc.get_members()) == 1
    assert len(fc.get_trainers()) == 1
    assert len(fc.get_pakets()) == 1


def test_jadwal_composition():
    fc = FitnessCenter("Test Center")
    member = Member("M101", "Sari", "081", "Tangerang", "2026-07-01")
    trainer = Trainer("T101", "Reno", "082", "Jakarta", "Strength", 70000)
    paket = PaketLatihan("P101", "Bulanan", 30, 250000, ["Locker"])
    jadwal = Jadwal("J101", member, trainer, paket, "2026-07-22", "18:00")

    fc.tambah_member(member)
    fc.tambah_trainer(trainer)
    fc.tambah_paket(paket)
    fc.tambah_jadwal(jadwal)

    assert fc.get_jadwals()[0].get_member().get_nama() == "Sari"
    assert fc.get_jadwals()[0].get_trainer().get_spesialisasi() == "Strength"


def test_pembayaran_dan_pendapatan():
    fc = FitnessCenter("Test Center")
    member = Member("M102", "Agus", "081", "Tangerang", "2026-07-01")
    paket = PaketLatihan("P102", "Premium", 30, 450000, ["Trainer"])
    bayar = Pembayaran("B102", member, paket, "2026-07-01", "Tunai", 450000)

    fc.tambah_member(member)
    fc.tambah_paket(paket)
    fc.tambah_pembayaran(bayar)

    assert fc.hitung_total_pendapatan() == 450000


def test_polymorphism():
    fc = FitnessCenter("Test Center")
    fc.tambah_member(Member("M103", "Lia", "081", "Tangerang", "2026-07-01"))
    fc.tambah_trainer(Trainer("T103", "Yoga", "082", "Jakarta", "Yoga", 60000))

    hasil = fc.tampilkan_semua_orang()
    assert "Member" in hasil[0]
    assert "Trainer" in hasil[1]


def test_simpan_muat_dan_laporan():
    with tempfile.TemporaryDirectory() as temp_dir:
        storage = JsonStorage(temp_dir)
        fc = FitnessCenter("Test Center", storage)
        fc.isi_data_awal()
        fc.simpan_data()

        fc_baru = FitnessCenter("Test Center", storage)
        fc_baru.muat_data()
        assert len(fc_baru.get_members()) == 2
        assert len(fc_baru.get_trainers()) == 2

        output_dir = Path(temp_dir) / "output"
        laporan = ReportGenerator(str(output_dir))
        txt = laporan.buat_laporan_txt(fc_baru)
        csv = laporan.buat_laporan_csv(fc_baru)
        assert txt.exists()
        assert csv.exists()


if __name__ == "__main__":
    test_tambah_data_dasar()
    test_jadwal_composition()
    test_pembayaran_dan_pendapatan()
    test_polymorphism()
    test_simpan_muat_dan_laporan()
    print("Semua 5 skenario pengujian berhasil.")
