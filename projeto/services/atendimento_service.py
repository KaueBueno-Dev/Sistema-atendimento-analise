from datetime import datetime

from models.atendimento import Atendimento
from services.atendente_service import AtendenteService
from services.cliente_service import ClienteService
from services.persistencia import Persistencia
from structures.normal_queue import NormalQueue
from structures.priority_queue import PriorityQueue
from structures.stack import Stack
from utils.logger import get_logger


class AtendimentoService:
    def __init__(
        self,
        cliente_service: ClienteService,
        atendente_service: AtendenteService,
        persistencia: Persistencia | None = None,
    ) -> None:
        self.cliente_service = cliente_service
        self.atendente_service = atendente_service
        self.persistencia = persistencia or Persistencia()
        self.logger = get_logger()
        self.atendimentos: list[Atendimento] = [
            Atendimento.from_dict(item)
            for item in self.persistencia.carregar("atendimentos.json")
        ]
        self.fila_comum = NormalQueue()
        self.fila_prioridade = PriorityQueue()
        self.pilha_desfazer = Stack()
        self._rebuild_queues()

    def abrir_atendimento(self, cliente_id: int) -> Atendimento:
        cliente = self.cliente_service.buscar_por_id(cliente_id)
        if cliente is None or not cliente.ativo:
            raise ValueError("Cliente nao encontrado ou inativo.")
        if self.cliente_tem_atendimento_aberto(cliente_id):
            raise ValueError("Cliente ja possui atendimento em aberto.")

        atendimento = Atendimento(
            id=self._proximo_id(),
            cliente_id=cliente.id,
            prioridade=cliente.prioridade,
        )
        self.atendimentos.append(atendimento)
        self._enqueue(atendimento)
        self.salvar()
        self.logger.info(
            "Atendimento aberto: id=%s cliente_id=%s",
            atendimento.id,
            cliente.id,
        )
        return atendimento

    def chamar_proximo(self, atendente_id: int) -> Atendimento:
        atendente = self.atendente_service.buscar_por_id(atendente_id)
        if atendente is None:
            raise ValueError("Atendente nao encontrado.")
        if atendente.ocupado:
            raise ValueError("Atendente ja esta ocupado.")

        atendimento = self.fila_prioridade.dequeue()
        if atendimento is None:
            atendimento = self.fila_comum.dequeue()
        if atendimento is None:
            raise ValueError("Nao ha atendimentos na fila.")

        atendimento.status = "em_atendimento"
        atendimento.chamado_em = datetime.now()
        atendimento.atendente_id = atendente_id
        self.atendente_service.marcar_ocupado(atendente_id, True)
        self.salvar()
        return atendimento

    def finalizar_atendimento(
        self,
        atendimento_id: int,
        duracao_minutos: int,
    ) -> Atendimento:
        if duracao_minutos <= 0:
            raise ValueError("Duracao deve ser maior que zero.")

        atendimento = self.buscar_por_id(atendimento_id)
        if atendimento is None or atendimento.status != "em_atendimento":
            raise ValueError("Atendimento inexistente ou nao esta em andamento.")

        atendimento.status = "finalizado"
        atendimento.finalizado_em = datetime.now()
        atendimento.duracao_minutos = duracao_minutos

        if atendimento.atendente_id is not None:
            self.atendente_service.marcar_ocupado(atendimento.atendente_id, False)

        self.pilha_desfazer.push(atendimento)
        self.salvar()
        self.logger.info("Atendimento finalizado: id=%s", atendimento.id)
        return atendimento

    def desfazer_ultima_finalizacao(self) -> Atendimento:
        atendimento = self.pilha_desfazer.pop()
        if atendimento is None:
            raise ValueError("Nao ha finalizacao para desfazer.")

        atendimento.status = "em_atendimento"
        atendimento.finalizado_em = None
        atendimento.duracao_minutos = None
        if atendimento.atendente_id is not None:
            self.atendente_service.marcar_ocupado(atendimento.atendente_id, True)

        self.salvar()
        self.logger.info("Finalizacao desfeita: atendimento_id=%s", atendimento.id)
        return atendimento

    def historico_cliente(self, cliente_id: int) -> list[Atendimento]:
        return [
            atendimento
            for atendimento in self.atendimentos
            if atendimento.cliente_id == cliente_id
        ]

    def cliente_tem_atendimento_aberto(self, cliente_id: int) -> bool:
        return any(
            atendimento.cliente_id == cliente_id
            and atendimento.status in {"na_fila", "em_atendimento"}
            for atendimento in self.atendimentos
        )

    def buscar_por_id(self, atendimento_id: int) -> Atendimento | None:
        for atendimento in self.atendimentos:
            if atendimento.id == atendimento_id:
                return atendimento
        return None

    def listar_filas(self) -> tuple[list[Atendimento], list[Atendimento]]:
        return self.fila_prioridade.to_list(), self.fila_comum.to_list()

    def salvar(self) -> None:
        self.persistencia.salvar(
            "atendimentos.json",
            [atendimento.to_dict() for atendimento in self.atendimentos],
        )

    def _enqueue(self, atendimento: Atendimento) -> None:
        if atendimento.prioridade:
            self.fila_prioridade.enqueue(atendimento)
        else:
            self.fila_comum.enqueue(atendimento)

    def _rebuild_queues(self) -> None:
        for atendimento in self.atendimentos:
            if atendimento.status == "na_fila":
                self._enqueue(atendimento)

    def _proximo_id(self) -> int:
        if not self.atendimentos:
            return 1
        return max(atendimento.id for atendimento in self.atendimentos) + 1
