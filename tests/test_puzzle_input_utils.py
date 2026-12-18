from shared.puzzle_input_utils import build_file_name, list_str_to_int, str_to_list_str


class TestFileUtils:
    def test_build_file_name_single_digit(self):
        assert build_file_name(1) == "day01.txt"

    def test_build_file_name_double_digit(self):
        assert build_file_name(12) == "day12.txt"

    def test_build_file_name_single_digit_example(self):
        assert build_file_name(1, 1) == "day01ex01.txt"

    def test_build_file_name_double_digit_example(self):
        assert build_file_name(12, 2) == "day12ex02.txt"


class TestTransformationUtils:
    def test_list_str_to_int(self):
        assert list_str_to_int(["1", "2", "3"]) == [1, 2, 3]

    def test_str_to_list_str(self):
        assert str_to_list_str("abc") == ["a", "b", "c"]
