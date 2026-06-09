import json
from pathlib import Path
from typing import Any


class Persistencia:
    def __init__(self, base_path: Path | None = None) -> None:
        self.base_path = base_path or Path(__file__).resolve().parents[1] / "data"
        self.base_path.mkdir(exist_ok=True)

    def carregar(self, arquivo: str) -> list[dict[str, Any]]:
        path = self.base_path / arquivo
        if not path.exists():
            return []

        with path.open("r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError(f"O arquivo {arquivo} deve conter uma lista JSON.")
        return data

    def salvar(self, arquivo: str, dados: list[dict[str, Any]]) -> None:
        path = self.base_path / arquivo
        with path.open("w", encoding="utf-8") as file:
            json.dump(dados, file, ensure_ascii=False, indent=2)
