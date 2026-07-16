from app.models.member import Member
from app.models.paket_latihan import PaketLatihan


class Pembayaran:
    """Class untuk transaksi pembayaran paket fitness."""

    def __init__(self, pembayaran_id: str, member: Member, paket: PaketLatihan,
                 tanggal_bayar: str, metode: str, jumlah_bayar: int, status: str = "Lunas"):
        self.__pembayaran_id = pembayaran_id
        self.__member = member
        self.__paket = paket
        self.__tanggal_bayar = tanggal_bayar
        self.__metode = metode
        self.__jumlah_bayar = jumlah_bayar
        self.__status = status

    def get_pembayaran_id(self) -> str:
        return self.__pembayaran_id

    def get_member(self) -> Member:
        return self.__member

    def get_paket(self) -> PaketLatihan:
        return self.__paket

    def get_tanggal_bayar(self) -> str:
        return self.__tanggal_bayar

    def get_metode(self) -> str:
        return self.__metode

    def set_metode(self, metode: str) -> None:
        if not metode.strip():
            raise ValueError("Metode pembayaran tidak boleh kosong.")
        self.__metode = metode

    def get_jumlah_bayar(self) -> int:
        return self.__jumlah_bayar

    def set_jumlah_bayar(self, jumlah_bayar: int) -> None:
        if jumlah_bayar < 0:
            raise ValueError("Jumlah bayar tidak boleh negatif.")
        self.__jumlah_bayar = jumlah_bayar

    def get_status(self) -> str:
        return self.__status

    def set_status(self, status: str) -> None:
        pilihan = ["Lunas", "Belum Lunas"]
        if status not in pilihan:
            raise ValueError("Status pembayaran harus Lunas atau Belum Lunas.")
        self.__status = status

    def get_info(self) -> str:
        return (
            f"{self.__pembayaran_id} | {self.__member.get_nama()} | "
            f"{self.__paket.get_nama_paket()} | Rp{self.__jumlah_bayar:,} | "
            f"{self.__metode} | {self.__status}"
        )

    def to_dict(self) -> dict:
        return {
            "pembayaran_id": self.__pembayaran_id,
            "member_id": self.__member.get_person_id(),
            "paket_id": self.__paket.get_paket_id(),
            "tanggal_bayar": self.__tanggal_bayar,
            "metode": self.__metode,
            "jumlah_bayar": self.__jumlah_bayar,
            "status": self.__status,
        }

    @staticmethod
    def from_dict(data: dict, member: Member, paket: PaketLatihan) -> "Pembayaran":
        return Pembayaran(
            data["pembayaran_id"],
            member,
            paket,
            data["tanggal_bayar"],
            data["metode"],
            int(data["jumlah_bayar"]),
            data.get("status", "Lunas"),
        )
