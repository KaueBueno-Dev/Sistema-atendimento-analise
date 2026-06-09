from dataclasses import dataclass


@dataclass
class Cliente:
    id: int
    nome: str
    telefone: str
    prioridade: bool = False
    ativo: bool = True

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "telefone": self.telefone,
            "prioridade": self.prioridade,
            "ativo": self.ativo,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Cliente":
        return cls(
            id=int(data["id"]),
            nome=data["nome"],
            telefone=data["telefone"],
            prioridade=bool(data.get("prioridade", False)),
            ativo=bool(data.get("ativo", True)),
        )
