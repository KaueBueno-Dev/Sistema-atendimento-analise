from dataclasses import dataclass
from datetime import datetime
from typing import Optional


DATETIME_FORMAT = "%Y-%m-%d %H:%M:%S"


@dataclass
class Atendimento:
    id: int
    cliente_id: int
    status: str = "na_fila"
    prioridade: bool = False
    criado_em: Optional[datetime] = None
    chamado_em: Optional[datetime] = None
    finalizado_em: Optional[datetime] = None
    duracao_minutos: Optional[int] = None
    atendente_id: Optional[int] = None

    def __post_init__(self) -> None:
        if self.criado_em is None:
            self.criado_em = datetime.now()

    def tempo_espera_minutos(self) -> int:
        fim = self.chamado_em or datetime.now()
        return int((fim - self.criado_em).total_seconds() // 60)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "cliente_id": self.cliente_id,
            "status": self.status,
            "prioridade": self.prioridade,
            "criado_em": self._format_datetime(self.criado_em),
            "chamado_em": self._format_datetime(self.chamado_em),
            "finalizado_em": self._format_datetime(self.finalizado_em),
            "duracao_minutos": self.duracao_minutos,
            "atendente_id": self.atendente_id,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Atendimento":
        return cls(
            id=int(data["id"]),
            cliente_id=int(data["cliente_id"]),
            status=data.get("status", "na_fila"),
            prioridade=bool(data.get("prioridade", False)),
            criado_em=cls._parse_datetime(data.get("criado_em")),
            chamado_em=cls._parse_datetime(data.get("chamado_em")),
            finalizado_em=cls._parse_datetime(data.get("finalizado_em")),
            duracao_minutos=data.get("duracao_minutos"),
            atendente_id=data.get("atendente_id"),
        )

    @staticmethod
    def _format_datetime(value: Optional[datetime]) -> Optional[str]:
        if value is None:
            return None
        return value.strftime(DATETIME_FORMAT)

    @staticmethod
    def _parse_datetime(value: Optional[str]) -> Optional[datetime]:
        if not value:
            return None
        return datetime.strptime(value, DATETIME_FORMAT)
