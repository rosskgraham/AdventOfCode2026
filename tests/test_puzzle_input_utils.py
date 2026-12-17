from shared.puzzle_input_utils import build_file_name, list_str_to_int


def test_build_file_name_single_digit():
    assert build_file_name(1) == "day01.txt"


def test_build_file_name_double_digit():
    assert build_file_name(12) == "day12.txt"


def test_build_file_name_single_digit_example():
    assert build_file_name(1, 1) == "day01ex01.txt"


def test_build_file_name_double_digit_example():
    assert build_file_name(12, 2) == "day12ex02.txt"

def test_list_str_to_int():
    assert list_str_to_int(["1","2","3"])==[1,2,3]
