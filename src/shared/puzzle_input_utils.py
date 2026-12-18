from pathlib import Path


def build_file_name(day_number: int, example: int | None = None) -> str:
    example_suffix = "" if example is None else f"ex{example:02}"
    return f"day{day_number:02}" + example_suffix + ".txt"


def read_input_text(day_number: int, example: int | None = None) -> str:
    file_name = build_file_name(day_number, example)
    data_path = (
        Path(__file__).parents[2] / "data"
    )  # potentially brittle method of finding data path
    puzzle_input_path = data_path / file_name
    puzzle_input_text = puzzle_input_path.read_text()
    return puzzle_input_text


def list_str_to_int(string_list: list[str]) -> list[int]:
    return [int(n) for n in string_list]


def str_to_list_str(string: str) -> list[str]:
    return [c for c in string]
