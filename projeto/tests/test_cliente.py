from pathlib import Path

import pytest

from services.cliente_service import ClienteService
from services.persistencia import Persistencia
from structures.linked_list import LinkedList


def test_cadastro_cliente(tmp_path: Path) -> None:
    service = ClienteService(Persistencia(tmp_path))

    cliente = service.cadastrar(1, "Ana", "9999-0000", True)

    assert cliente.id == 1
    assert cliente.prioridade is True
    assert service.buscar_por_id(1).nome == "Ana"


def test_cadastro_cliente_id_duplicado(tmp_path: Path) -> None:
    service = ClienteService(Persistencia(tmp_path))
    service.cadastrar(1, "Ana", "9999-0000", False)

    with pytest.raises(ValueError):
        service.cadastrar(1, "Outra Ana", "9999-1111", False)


def test_remocao_lista_encadeada() -> None:
    linked_list = LinkedList()
    linked_list.append({"id": 1})
    linked_list.append({"id": 2})

    removed = linked_list.remove(lambda item: item["id"] == 1)

    assert removed == {"id": 1}
    assert linked_list.to_list() == [{"id": 2}]
