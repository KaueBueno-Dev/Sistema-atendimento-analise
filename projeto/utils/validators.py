def validate_positive_int(value: str, field_name: str) -> int:
    try:
        number = int(value)
    except ValueError as exc:
        raise ValueError(f"{field_name} deve ser um numero inteiro.") from exc

    if number <= 0:
        raise ValueError(f"{field_name} deve ser maior que zero.")
    return number


def validate_non_empty(value: str, field_name: str) -> str:
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"{field_name} nao pode ficar vazio.")
    return cleaned


def parse_yes_no(value: str) -> bool:
    normalized = value.strip().lower()
    if normalized in {"s", "sim", "y", "yes"}:
        return True
    if normalized in {"n", "nao", "não", "no"}:
        return False
    raise ValueError("Informe sim ou nao.")
