from models.cliente import Cliente
from structures.binary_search import binary_search_by_id
from utils.sorting import merge_sort


def test_busca_binaria_por_id() -> None:
    clientes = [
        Cliente(3, "Carla", "3333"),
        Cliente(1, "Ana", "1111"),
        Cliente(2, "Bruno", "2222"),
    ]
    ordenados = merge_sort(clientes, key=lambda cliente: cliente.id)

    resultado = binary_search_by_id(ordenados, 2)

    assert resultado is not None
    assert resultado.nome == "Bruno"


def test_busca_binaria_nao_encontrado() -> None:
    clientes = [Cliente(1, "Ana", "1111")]

    assert binary_search_by_id(clientes, 99) is None
