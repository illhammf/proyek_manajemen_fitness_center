import csv
from pathlib import Path


class ReportGenerator:
    """Class untuk membuat laporan dari data FitnessCenter."""

    def __init__(self, output_folder: str = "output"):
        self.__output_folder = Path(output_folder)
        self.__output_folder.mkdir(parents=True, exist_ok=True)

    def buat_laporan_txt(self, fitness_center) -> Path:
        path = self.__output_folder / "laporan_fitness_center.txt"
        with path.open("w", encoding="utf-8") as file:
            file.write("LAPORAN SISTEM MANAJEMEN FITNESS CENTER\n")
            file.write("========================================\n")
            file.write(f"Total member      : {len(fitness_center.get_members())}\n")
            file.write(f"Total trainer     : {len(fitness_center.get_trainers())}\n")
            file.write(f"Total paket       : {len(fitness_center.get_pakets())}\n")
            file.write(f"Total jadwal      : {len(fitness_center.get_jadwals())}\n")
            file.write(f"Total pembayaran  : {len(fitness_center.get_pembayarans())}\n")
            file.write(f"Pendapatan        : Rp{fitness_center.hitung_total_pendapatan():,}\n")
            file.write("\nDAFTAR JADWAL\n")
            for jadwal in fitness_center.get_jadwals():
                file.write(f"- {jadwal.get_info()}\n")
        return path

    def buat_laporan_csv(self, fitness_center) -> Path:
        path = self.__output_folder / "laporan_pembayaran.csv"
        with path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(["ID", "Member", "Paket", "Tanggal", "Metode", "Jumlah", "Status"])
            for bayar in fitness_center.get_pembayarans():
                writer.writerow([
                    bayar.get_pembayaran_id(),
                    bayar.get_member().get_nama(),
                    bayar.get_paket().get_nama_paket(),
                    bayar.get_tanggal_bayar(),
                    bayar.get_metode(),
                    bayar.get_jumlah_bayar(),
                    bayar.get_status(),
                ])
        return path
