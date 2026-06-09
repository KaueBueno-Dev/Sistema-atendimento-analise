from models.cliente import Cliente
from services.persistencia import Persistencia
from structures.binary_search import binary_search_by_id
from structures.linked_list import LinkedList
from utils.logger import get_logger
from utils.sorting import merge_sort


class ClienteService:
    def __init__(self, persistencia: Persistencia | None = None) -> None:
        self.persistencia = persistencia or Persistencia()
        self.logger = get_logger()
        self.clientes: list[Cliente] = [
            Cliente.from_dict(item)
            for item in self.persistencia.carregar("clientes.json")
        ]
        self.clientes_ativos = LinkedList()
        self._rebuild_linked_list()

    def cadastrar(
        self,
        cliente_id: int,
        nome: str,
        telefone: str,
        prioridade: bool,
    ) -> Cliente:
        if self.buscar_por_id(cliente_id) is not None:
            raise ValueError("Ja existe cliente com este ID.")
        if not nome.strip() or not telefone.strip():
            raise ValueError("Nome e telefone sao obrigatorios.")

        cliente = Cliente(cliente_id, nome.strip(), telefone.strip(), prioridade)
        self.clientes.append(cliente)
        self.clientes_ativos.append(cliente)
        self.salvar()
        self.logger.info("Cliente cadastrado: id=%s nome=%s", cliente.id, cliente.nome)
        return cliente

    def buscar_por_id(self, cliente_id: int) -> Cliente | None:
        ordered = self.vetor_ordenado_por_id()
        return binary_search_by_id(ordered, cliente_id)

    def vetor_ordenado_por_id(self) -> list[Cliente]:
        return merge_sort(self.clientes, key=lambda cliente: cliente.id)

    def vetor_temporario_nao_ordenado(self) -> list[Cliente]:
        return self.clientes[:]

    def remover_inativo(self, cliente_id: int, tem_atendimento_aberto: bool) -> Cliente:
        if tem_atendimento_aberto:
            raise ValueError("Cliente possui atendimento em aberto.")

        cliente = self.clientes_ativos.remove(lambda item: item.id == cliente_id)
        if cliente is None:
            raise ValueError("Cliente ativo nao encontrado.")

        cliente.ativo = False
        self.salvar()
        self.logger.info("Cliente removido/inativado: id=%s", cliente.id)
        return cliente

    def listar_ativos(self) -> list[Cliente]:
        return self.clientes_ativos.to_list()

    def salvar(self) -> None:
        self.persistencia.salvar(
            "clientes.json",
            [cliente.to_dict() for cliente in self.clientes],
        )

    def _rebuild_linked_list(self) -> None:
        self.clientes_ativos = LinkedList()
        for cliente in self.clientes:
            if cliente.ativo:
                self.clientes_ativos.append(cliente)
