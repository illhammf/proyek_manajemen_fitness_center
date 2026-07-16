import json
from pathlib import Path


class JsonStorage:
    """Class untuk membaca dan menulis data JSON.

    Class ini dipisahkan dari FitnessCenter agar tanggung jawabnya jelas.
    FitnessCenter mengurus logika bisnis, sedangkan JsonStorage mengurus file.
    """

    def __init__(self, folder: str = "data"):
        self.__folder = Path(folder)
        self.__folder.mkdir(parents=True, exist_ok=True)

    def get_path(self, filename: str) -> Path:
        return self.__folder / filename

    def read_json(self, filename: str, default):
        path = self.get_path(filename)
        if not path.exists():
            return default
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    def write_json(self, filename: str, data) -> None:
        path = self.get_path(filename)
        with path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

    def reset_file(self, filename: str, default) -> None:
        self.write_json(filename, default)
