from app.models.person import Person


class Member(Person):
    """Class turunan Person untuk data member fitness center."""

    def __init__(self, person_id: str, nama: str, telepon: str, alamat: str,
                 tanggal_daftar: str, status: str = "Aktif"):
        super().__init__(person_id, nama, telepon, alamat)
        # Atribut private memakai dua underscore.
        # Data hanya diubah melalui getter dan setter.
        self.__tanggal_daftar = tanggal_daftar
        self.__status = status

    def get_tanggal_daftar(self) -> str:
        return self.__tanggal_daftar

    def set_tanggal_daftar(self, tanggal_daftar: str) -> None:
        self.__tanggal_daftar = tanggal_daftar

    def get_status(self) -> str:
        return self.__status

    def set_status(self, status: str) -> None:
        pilihan = ["Aktif", "Nonaktif"]
        if status not in pilihan:
            raise ValueError("Status member harus Aktif atau Nonaktif.")
        self.__status = status

    def nonaktifkan(self) -> None:
        self.__status = "Nonaktif"

    def aktifkan(self) -> None:
        self.__status = "Aktif"

    # Polymorphism: method dari Person dioverride.
    def get_role(self) -> str:
        return "Member"

    # Polymorphism: method get_info juga dioverride agar tampil lebih spesifik.
    def get_info(self) -> str:
        return (
            f"Member | {self._person_id} | {self._nama} | "
            f"Status: {self.__status} | Daftar: {self.__tanggal_daftar}"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "tanggal_daftar": self.__tanggal_daftar,
            "status": self.__status,
        })
        return data

    @staticmethod
    def from_dict(data: dict) -> "Member":
        return Member(
            data["person_id"],
            data["nama"],
            data["telepon"],
            data["alamat"],
            data["tanggal_daftar"],
            data.get("status", "Aktif"),
        )
