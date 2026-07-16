from app.models.member import Member
from app.models.trainer import Trainer
from app.models.paket_latihan import PaketLatihan
from app.models.jadwal import Jadwal
from app.models.pembayaran import Pembayaran
from app.storage.json_storage import JsonStorage


class FitnessCenter:
    """Class utama untuk mengelola seluruh proses fitness center.

    Composition diterapkan karena class ini memiliki kumpulan objek Member,
    Trainer, PaketLatihan, Jadwal, dan Pembayaran.
    """

    def __init__(self, nama: str, storage: JsonStorage | None = None):
        self.__nama = nama
        self.__storage = storage if storage else JsonStorage()
        self.__members: list[Member] = []
        self.__trainers: list[Trainer] = []
        self.__pakets: list[PaketLatihan] = []
        self.__jadwals: list[Jadwal] = []
        self.__pembayarans: list[Pembayaran] = []

    def get_nama(self) -> str:
        return self.__nama

    def set_nama(self, nama: str) -> None:
        if not nama.strip():
            raise ValueError("Nama fitness center tidak boleh kosong.")
        self.__nama = nama

    def get_members(self) -> list[Member]:
        return self.__members

    def get_trainers(self) -> list[Trainer]:
        return self.__trainers

    def get_pakets(self) -> list[PaketLatihan]:
        return self.__pakets

    def get_jadwals(self) -> list[Jadwal]:
        return self.__jadwals

    def get_pembayarans(self) -> list[Pembayaran]:
        return self.__pembayarans

    def tambah_member(self, member: Member) -> None:
        if self.cari_member_by_id(member.get_person_id()):
            raise ValueError("ID member sudah digunakan.")
        self.__members.append(member)

    def tambah_trainer(self, trainer: Trainer) -> None:
        if self.cari_trainer_by_id(trainer.get_person_id()):
            raise ValueError("ID trainer sudah digunakan.")
        self.__trainers.append(trainer)

    def tambah_paket(self, paket: PaketLatihan) -> None:
        if self.cari_paket_by_id(paket.get_paket_id()):
            raise ValueError("ID paket sudah digunakan.")
        self.__pakets.append(paket)

    def tambah_jadwal(self, jadwal: Jadwal) -> None:
        if self.cari_jadwal_by_id(jadwal.get_jadwal_id()):
            raise ValueError("ID jadwal sudah digunakan.")
        self.__jadwals.append(jadwal)

    def tambah_pembayaran(self, pembayaran: Pembayaran) -> None:
        if self.cari_pembayaran_by_id(pembayaran.get_pembayaran_id()):
            raise ValueError("ID pembayaran sudah digunakan.")
        self.__pembayarans.append(pembayaran)

    def cari_member_by_id(self, member_id: str) -> Member | None:
        for member in self.__members:
            if member.get_person_id() == member_id:
                return member
        return None

    def cari_trainer_by_id(self, trainer_id: str) -> Trainer | None:
        for trainer in self.__trainers:
            if trainer.get_person_id() == trainer_id:
                return trainer
        return None

    def cari_paket_by_id(self, paket_id: str) -> PaketLatihan | None:
        for paket in self.__pakets:
            if paket.get_paket_id() == paket_id:
                return paket
        return None

    def cari_jadwal_by_id(self, jadwal_id: str) -> Jadwal | None:
        for jadwal in self.__jadwals:
            if jadwal.get_jadwal_id() == jadwal_id:
                return jadwal
        return None

    def cari_pembayaran_by_id(self, pembayaran_id: str) -> Pembayaran | None:
        for pembayaran in self.__pembayarans:
            if pembayaran.get_pembayaran_id() == pembayaran_id:
                return pembayaran
        return None

    def cari_member_by_nama(self, keyword: str) -> list[Member]:
        keyword = keyword.lower()
        return [m for m in self.__members if keyword in m.get_nama().lower()]

    def cari_trainer_by_spesialisasi(self, keyword: str) -> list[Trainer]:
        keyword = keyword.lower()
        return [t for t in self.__trainers if keyword in t.get_spesialisasi().lower()]

    def filter_jadwal_by_status(self, status: str) -> list[Jadwal]:
        return [j for j in self.__jadwals if j.get_status() == status]

    def hapus_member(self, member_id: str) -> bool:
        member = self.cari_member_by_id(member_id)
        if not member:
            return False
        self.__members.remove(member)
        return True

    def hapus_trainer(self, trainer_id: str) -> bool:
        trainer = self.cari_trainer_by_id(trainer_id)
        if not trainer:
            return False
        self.__trainers.remove(trainer)
        return True

    def hapus_paket(self, paket_id: str) -> bool:
        paket = self.cari_paket_by_id(paket_id)
        if not paket:
            return False
        self.__pakets.remove(paket)
        return True

    def hitung_total_pendapatan(self) -> int:
        return sum(bayar.get_jumlah_bayar() for bayar in self.__pembayarans if bayar.get_status() == "Lunas")

    def hitung_jadwal_aktif(self) -> int:
        return len(self.filter_jadwal_by_status("Terjadwal"))

    def tampilkan_semua_orang(self) -> list[str]:
        """Contoh polymorphism.

        Objek Member dan Trainer diperlakukan sebagai Person.
        Method get_info() akan menjalankan versi milik masing-masing class.
        """
        orang = self.__members + self.__trainers
        return [item.get_info() for item in orang]

    def simpan_data(self) -> None:
        self.__storage.write_json("members.json", [m.to_dict() for m in self.__members])
        self.__storage.write_json("trainers.json", [t.to_dict() for t in self.__trainers])
        self.__storage.write_json("pakets.json", [p.to_dict() for p in self.__pakets])
        self.__storage.write_json("jadwals.json", [j.to_dict() for j in self.__jadwals])
        self.__storage.write_json("pembayarans.json", [p.to_dict() for p in self.__pembayarans])

    def muat_data(self) -> None:
        self.__members = [Member.from_dict(data) for data in self.__storage.read_json("members.json", [])]
        self.__trainers = [Trainer.from_dict(data) for data in self.__storage.read_json("trainers.json", [])]
        self.__pakets = [PaketLatihan.from_dict(data) for data in self.__storage.read_json("pakets.json", [])]

        self.__jadwals = []
        for data in self.__storage.read_json("jadwals.json", []):
            member = self.cari_member_by_id(data["member_id"])
            trainer = self.cari_trainer_by_id(data["trainer_id"])
            paket = self.cari_paket_by_id(data["paket_id"])
            if member and trainer and paket:
                self.__jadwals.append(Jadwal.from_dict(data, member, trainer, paket))

        self.__pembayarans = []
        for data in self.__storage.read_json("pembayarans.json", []):
            member = self.cari_member_by_id(data["member_id"])
            paket = self.cari_paket_by_id(data["paket_id"])
            if member and paket:
                self.__pembayarans.append(Pembayaran.from_dict(data, member, paket))

    def isi_data_awal(self) -> None:
        """Membuat data awal jika file JSON masih kosong."""
        if self.__members or self.__trainers or self.__pakets:
            return
        self.tambah_member(Member("M001", "Raka Pratama", "081234560001", "Tangerang", "2026-07-01"))
        self.tambah_member(Member("M002", "Sinta Lestari", "081234560002", "Jakarta", "2026-07-03"))
        self.tambah_trainer(Trainer("T001", "Andi Saputra", "081234560010", "Tangerang", "Strength Training", 75000))
        self.tambah_trainer(Trainer("T002", "Maya Fitri", "081234560011", "Jakarta", "Yoga dan Mobility", 65000))
        self.tambah_paket(PaketLatihan("P001", "Basic Monthly", 30, 250000, ["Gym area", "Locker"]))
        self.tambah_paket(PaketLatihan("P002", "Premium Coaching", 30, 450000, ["Gym area", "Locker", "Trainer 4 sesi"]))
        self.tambah_jadwal(Jadwal("J001", self.__members[0], self.__trainers[0], self.__pakets[1], "2026-07-20", "17:00"))
        self.tambah_jadwal(Jadwal("J002", self.__members[1], self.__trainers[1], self.__pakets[0], "2026-07-21", "08:00"))
        self.tambah_pembayaran(Pembayaran("B001", self.__members[0], self.__pakets[1], "2026-07-01", "Transfer", 450000))
        self.tambah_pembayaran(Pembayaran("B002", self.__members[1], self.__pakets[0], "2026-07-03", "Tunai", 250000))
