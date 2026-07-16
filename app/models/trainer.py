from app.models.person import Person


class Trainer(Person):
    """Class turunan Person untuk data trainer."""

    def __init__(self, person_id: str, nama: str, telepon: str, alamat: str,
                 spesialisasi: str, tarif_per_sesi: int):
        super().__init__(person_id, nama, telepon, alamat)
        self.__spesialisasi = spesialisasi
        self.__tarif_per_sesi = tarif_per_sesi

    def get_spesialisasi(self) -> str:
        return self.__spesialisasi

    def set_spesialisasi(self, spesialisasi: str) -> None:
        if not spesialisasi.strip():
            raise ValueError("Spesialisasi tidak boleh kosong.")
        self.__spesialisasi = spesialisasi

    def get_tarif_per_sesi(self) -> int:
        return self.__tarif_per_sesi

    def set_tarif_per_sesi(self, tarif: int) -> None:
        if tarif < 0:
            raise ValueError("Tarif tidak boleh negatif.")
        self.__tarif_per_sesi = tarif

    # Polymorphism: override method parent.
    def get_role(self) -> str:
        return "Trainer"

    def get_info(self) -> str:
        return (
            f"Trainer | {self._person_id} | {self._nama} | "
            f"Spesialisasi: {self.__spesialisasi} | Tarif: Rp{self.__tarif_per_sesi:,}"
        )

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "spesialisasi": self.__spesialisasi,
            "tarif_per_sesi": self.__tarif_per_sesi,
        })
        return data

    @staticmethod
    def from_dict(data: dict) -> "Trainer":
        return Trainer(
            data["person_id"],
            data["nama"],
            data["telepon"],
            data["alamat"],
            data["spesialisasi"],
            int(data["tarif_per_sesi"]),
        )
