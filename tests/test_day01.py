import pytest

from day01 import day_01_part_1, day_01_part_2, most_common
from shared.puzzle_input_utils import list_str_to_int, read_input_text


@pytest.fixture
def test_data() -> list[int]:

    return list_str_to_int(read_input_text(1, 1).splitlines())


class TestPart1:
    def test_day01_part_1(self, test_data):
        assert day_01_part_1(test_data) == 186276


class TestPart2:
    def test_day01_part_2(self, test_data):
        assert day_01_part_2(test_data) == 193050


class TestShared:
    def test_most_common(self, test_data):
        assert most_common(test_data, 3) == [43, 57, 76]

    def test_most_common_reverse(self, test_data):
        assert most_common(test_data, 3, reverse=True) == [45, 55, 78]
