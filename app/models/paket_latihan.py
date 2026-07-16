class PaketLatihan:
    """Class untuk data paket latihan atau membership."""

    def __init__(self, paket_id: str, nama_paket: str, durasi_hari: int, harga: int, fasilitas: list[str]):
        self.__paket_id = paket_id
        self.__nama_paket = nama_paket
        self.__durasi_hari = durasi_hari
        self.__harga = harga
        self.__fasilitas = fasilitas

    def get_paket_id(self) -> str:
        return self.__paket_id

    def get_nama_paket(self) -> str:
        return self.__nama_paket

    def set_nama_paket(self, nama_paket: str) -> None:
        if not nama_paket.strip():
            raise ValueError("Nama paket tidak boleh kosong.")
        self.__nama_paket = nama_paket

    def get_durasi_hari(self) -> int:
        return self.__durasi_hari

    def set_durasi_hari(self, durasi_hari: int) -> None:
        if durasi_hari <= 0:
            raise ValueError("Durasi paket harus lebih dari 0 hari.")
        self.__durasi_hari = durasi_hari

    def get_harga(self) -> int:
        return self.__harga

    def set_harga(self, harga: int) -> None:
        if harga < 0:
            raise ValueError("Harga tidak boleh negatif.")
        self.__harga = harga

    def get_fasilitas(self) -> list[str]:
        return self.__fasilitas

    def tambah_fasilitas(self, fasilitas: str) -> None:
        if fasilitas and fasilitas not in self.__fasilitas:
            self.__fasilitas.append(fasilitas)

    def hapus_fasilitas(self, fasilitas: str) -> None:
        if fasilitas in self.__fasilitas:
            self.__fasilitas.remove(fasilitas)

    def hitung_diskon(self, persentase: float) -> int:
        """Menghitung harga setelah diskon."""
        if persentase < 0 or persentase > 100:
            raise ValueError("Diskon harus berada pada rentang 0 sampai 100.")
        return int(self.__harga - (self.__harga * persentase / 100))

    def get_info(self) -> str:
        fasilitas = ", ".join(self.__fasilitas)
        return (
            f"{self.__paket_id} | {self.__nama_paket} | "
            f"{self.__durasi_hari} hari | Rp{self.__harga:,} | {fasilitas}"
        )

    def to_dict(self) -> dict:
        return {
            "paket_id": self.__paket_id,
            "nama_paket": self.__nama_paket,
            "durasi_hari": self.__durasi_hari,
            "harga": self.__harga,
            "fasilitas": self.__fasilitas,
        }

    @staticmethod
    def from_dict(data: dict) -> "PaketLatihan":
        return PaketLatihan(
            data["paket_id"],
            data["nama_paket"],
            int(data["durasi_hari"]),
            int(data["harga"]),
            list(data.get("fasilitas", [])),
        )
