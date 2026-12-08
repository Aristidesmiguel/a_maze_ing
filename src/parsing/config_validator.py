from typing import Any


EXPECTED = {
    "WIDTH": int,
    "HEIGHT": int,
    "ENTRY": tuple,
    "EXIT": tuple,
    "OUTPUT_FILE": str,
    "PERFECT": bool,
    "SEED": int
}


def data_validator(data: str) -> dict[str, str | int | bool] | None:
    from .config_parser import parser_of_data

    filtered_data: dict[str, str | int | bool] = parser_of_data(data=data)
    new_data = _validate_data(filtered_data)
    return new_data


def _validate_data(
    datas: dict[str, str | int | bool]
) -> dict[str, str | int | bool] | None:

    if not datas:
        return None

    for key, expected in EXPECTED.items():
        if key not in datas:
            print(f"Missing key: {key}")
            return None

        value = datas[key]

        is_bool_as_int = expected is int and isinstance(value, bool)

        if not isinstance(value, expected) or is_bool_as_int:
            print(
                f"[ErrorType] - Invalid type for {key}: expected "
                f"{expected.__name__}, got {type(value).__name__}"
            )
            return None
        if compare_values(datas):
            return None
    return datas


def compare_values(data: dict[str, Any]) -> bool:
    """Valida ENTRY e EXIT. Devolve True se encontrar um erro."""
    width: int = data['WIDTH']
    height: int = data['HEIGHT']
    entry: tuple[int, int] = data['ENTRY']
    exit_: tuple[int, int] = data['EXIT']

    if entry == exit_:
        print("[Error] - 'ENTRY' and 'EXIT' cannot be the same.")
        return True

    for name, (x, y) in (('ENTRY', entry), ('EXIT', exit_)):
        if not 0 <= x < width:
            print(
                f"[Error] - '{name}' x={x} must be between 0 and {width - 1}."
                )
            return True
        if not 0 <= y < height:
            print(
                f"[Error] - '{name}' y={y} must be between 0 and {height - 1}."
                )
            return True

    return False
