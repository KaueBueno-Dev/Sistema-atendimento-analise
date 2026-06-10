import csv
from collections import Counter
from datetime import datetime
from pathlib import Path
from typing import Optional

from models.atendimento import Atendimento, DATETIME_FORMAT
from utils.recursive_utils import count_atendimentos_recursively
from utils.sorting import merge_sort


class RelatorioService:
    def __init__(self, atendimentos: list[Atendimento]) -> None:
        self.atendimentos = atendimentos

    def tempo_medio_atendimento(self) -> float:
        finalizados = [
            atendimento
            for atendimento in self.atendimentos
            if atendimento.status == "finalizado"
            and atendimento.duracao_minutos is not None
        ]
        if not finalizados:
            return 0.0
        total = sum(atendimento.duracao_minutos or 0 for atendimento in finalizados)
        return total / len(finalizados)

    def filtrar_por_data(
        self,
        inicio: Optional[datetime],
        fim: Optional[datetime],
    ) -> list[Atendimento]:
        result = []
        for atendimento in self.atendimentos:
            data = atendimento.finalizado_em or atendimento.criado_em
            if inicio is not None and data < inicio:
                continue
            if fim is not None and data > fim:
                continue
            result.append(atendimento)
        return result

    def top_5_clientes_mais_atendidos(self) -> list[tuple[int, int]]:
        finalizados = [
            atendimento
            for atendimento in self.atendimentos
            if atendimento.status == "finalizado"
        ]
        counts = Counter(atendimento.cliente_id for atendimento in finalizados)
        ordered = merge_sort(list(counts.items()), key=lambda item: -item[1])
        return ordered[:5]

    def top_5_clientes_mais_atendidos_recursivo(self) -> list[tuple[int, int]]:
        cliente_ids = sorted({item.cliente_id for item in self.atendimentos})
        contagens = [
            (
                cliente_id,
                count_atendimentos_recursively(self.atendimentos, cliente_id),
            )
            for cliente_id in cliente_ids
        ]
        return merge_sort(contagens, key=lambda item: -item[1])[:5]

    def alertas_tempo_espera(self, limite_minutos: int = 30) -> list[Atendimento]:
        return [
            atendimento
            for atendimento in self.atendimentos
            if atendimento.status == "na_fila"
            and atendimento.tempo_espera_minutos() >= limite_minutos
        ]

    def exportar_csv(self, path: Path) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(
                [
                    "id",
                    "cliente_id",
                    "status",
                    "prioridade",
                    "criado_em",
                    "finalizado_em",
                    "duracao_minutos",
                    "atendente_id",
                ]
            )
            for atendimento in self.atendimentos:
                writer.writerow(
                    [
                        atendimento.id,
                        atendimento.cliente_id,
                        atendimento.status,
                        "sim" if atendimento.prioridade else "nao",
                        atendimento.criado_em.strftime(DATETIME_FORMAT),
                        atendimento.finalizado_em.strftime(DATETIME_FORMAT)
                        if atendimento.finalizado_em
                        else "",
                        atendimento.duracao_minutos or "",
                        atendimento.atendente_id or "",
                    ]
                )
