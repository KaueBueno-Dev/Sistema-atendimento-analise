from models.atendimento import Atendimento


def count_atendimentos_recursively(
    atendimentos: list[Atendimento],
    cliente_id: int,
    index: int = 0,
) -> int:
    if index >= len(atendimentos):
        return 0

    current = 1 if atendimentos[index].cliente_id == cliente_id else 0
    return current + count_atendimentos_recursively(
        atendimentos,
        cliente_id,
        index + 1,
    )
