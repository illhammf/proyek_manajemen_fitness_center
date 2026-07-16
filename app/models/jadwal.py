from app.models.member import Member
from app.models.trainer import Trainer
from app.models.paket_latihan import PaketLatihan


class Jadwal:
    """Class untuk jadwal latihan.

    Composition terlihat pada atribut member, trainer, dan paket.
    Jadwal tidak hanya menyimpan id, tetapi juga memiliki objek dari class lain.
    """

    def __init__(self, jadwal_id: str, member: Member, trainer: Trainer,
                 paket: PaketLatihan, tanggal: str, jam: str, status: str = "Terjadwal"):
        self.__jadwal_id = jadwal_id
        self.__member = member
        self.__trainer = trainer
        self.__paket = paket
        self.__tanggal = tanggal
        self.__jam = jam
        self.__status = status

    def get_jadwal_id(self) -> str:
        return self.__jadwal_id

    def get_member(self) -> Member:
        return self.__member

    def set_member(self, member: Member) -> None:
        self.__member = member

    def get_trainer(self) -> Trainer:
        return self.__trainer

    def set_trainer(self, trainer: Trainer) -> None:
        self.__trainer = trainer

    def get_paket(self) -> PaketLatihan:
        return self.__paket

    def set_paket(self, paket: PaketLatihan) -> None:
        self.__paket = paket

    def get_tanggal(self) -> str:
        return self.__tanggal

    def set_tanggal(self, tanggal: str) -> None:
        self.__tanggal = tanggal

    def get_jam(self) -> str:
        return self.__jam

    def set_jam(self, jam: str) -> None:
        self.__jam = jam

    def get_status(self) -> str:
        return self.__status

    def ubah_status(self, status: str) -> None:
        pilihan = ["Terjadwal", "Selesai", "Batal"]
        if status not in pilihan:
            raise ValueError("Status jadwal harus Terjadwal, Selesai, atau Batal.")
        self.__status = status

    def selesai(self) -> None:
        self.__status = "Selesai"

    def batal(self) -> None:
        self.__status = "Batal"

    def get_info(self) -> str:
        return (
            f"{self.__jadwal_id} | {self.__tanggal} {self.__jam} | "
            f"Member: {self.__member.get_nama()} | Trainer: {self.__trainer.get_nama()} | "
            f"Paket: {self.__paket.get_nama_paket()} | Status: {self.__status}"
        )

    def to_dict(self) -> dict:
        return {
            "jadwal_id": self.__jadwal_id,
            "member_id": self.__member.get_person_id(),
            "trainer_id": self.__trainer.get_person_id(),
            "paket_id": self.__paket.get_paket_id(),
            "tanggal": self.__tanggal,
            "jam": self.__jam,
            "status": self.__status,
        }

    @staticmethod
    def from_dict(data: dict, member: Member, trainer: Trainer, paket: PaketLatihan) -> "Jadwal":
        return Jadwal(
            data["jadwal_id"],
            member,
            trainer,
            paket,
            data["tanggal"],
            data["jam"],
            data.get("status", "Terjadwal"),
        )
