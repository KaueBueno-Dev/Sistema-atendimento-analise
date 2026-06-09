from models.atendente import Atendente
from services.persistencia import Persistencia
from utils.logger import get_logger


class AtendenteService:
    def __init__(self, persistencia: Persistencia | None = None) -> None:
        self.persistencia = persistencia or Persistencia()
        self.logger = get_logger()
        self.atendentes: list[Atendente] = [
            Atendente.from_dict(item)
            for item in self.persistencia.carregar("atendentes.json")
        ]

    def cadastrar(self, atendente_id: int, nome: str) -> Atendente:
        if self.buscar_por_id(atendente_id) is not None:
            raise ValueError("Ja existe atendente com este ID.")
        if not nome.strip():
            raise ValueError("Nome e obrigatorio.")

        atendente = Atendente(atendente_id, nome.strip())
        self.atendentes.append(atendente)
        self.salvar()
        self.logger.info(
            "Atendente cadastrado: id=%s nome=%s",
            atendente.id,
            atendente.nome,
        )
        return atendente

    def buscar_por_id(self, atendente_id: int) -> Atendente | None:
        for atendente in self.atendentes:
            if atendente.id == atendente_id:
                return atendente
        return None

    def marcar_ocupado(self, atendente_id: int, ocupado: bool) -> None:
        atendente = self.buscar_por_id(atendente_id)
        if atendente is None:
            raise ValueError("Atendente nao encontrado.")

        atendente.ocupado = ocupado
        self.salvar()

    def salvar(self) -> None:
        self.persistencia.salvar(
            "atendentes.json",
            [atendente.to_dict() for atendente in self.atendentes],
        )
