from dataclasses import dataclass


@dataclass
class Atendente:
    id: int
    nome: str
    ocupado: bool = False

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "ocupado": self.ocupado,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Atendente":
        return cls(
            id=int(data["id"]),
            nome=data["nome"],
            ocupado=bool(data.get("ocupado", False)),
        )
