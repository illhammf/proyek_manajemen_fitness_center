from abc import ABC, abstractmethod


class Person(ABC):
    """Class abstrak untuk menyimpan data umum manusia.

    Class ini menjadi parent untuk Member dan Trainer.
    Tujuannya agar atribut umum seperti id, nama, nomor telepon,
    dan alamat tidak ditulis berulang di class turunan.
    """

    def __init__(self, person_id: str, nama: str, telepon: str, alamat: str):
        # Atribut protected memakai satu underscore.
        # Atribut ini dapat dipakai class turunan, tetapi tetap tidak diakses langsung dari luar class.
        self._person_id = person_id
        self._nama = nama
        self._telepon = telepon
        self._alamat = alamat

    def get_person_id(self) -> str:
        return self._person_id

    def get_nama(self) -> str:
        return self._nama

    def set_nama(self, nama: str) -> None:
        if not nama.strip():
            raise ValueError("Nama tidak boleh kosong.")
        self._nama = nama

    def get_telepon(self) -> str:
        return self._telepon

    def set_telepon(self, telepon: str) -> None:
        if not telepon.strip():
            raise ValueError("Nomor telepon tidak boleh kosong.")
        self._telepon = telepon

    def get_alamat(self) -> str:
        return self._alamat

    def set_alamat(self, alamat: str) -> None:
        self._alamat = alamat

    @abstractmethod
    def get_role(self) -> str:
        """Method abstrak untuk polymorphism.

        Class turunan wajib menulis ulang method ini.
        """
        pass

    def get_info(self) -> str:
        """Method umum yang dapat dioverride oleh class turunan."""
        return f"{self.get_role()} | {self._person_id} | {self._nama} | {self._telepon}"

    def to_dict(self) -> dict:
        return {
            "person_id": self._person_id,
            "nama": self._nama,
            "telepon": self._telepon,
            "alamat": self._alamat,
        }
