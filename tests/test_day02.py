from day02 import day_02_part_1, day_02_part_2
from shared.puzzle_input_utils import str_to_list_str


class TestPart1:
    def test_part1_ex1(self):
        assert day_02_part_1("obbvb") == 16

    def test_part1_ex2(self):
        assert day_02_part_1("roygbv") == 11

    def test_part1_ex3(self):
        assert day_02_part_1("vbgyor") == 30

    def test_part1_ex4(self):
        assert day_02_part_1("vvvvvv") == 35


class TestPart2:
    def test_part2_ex1(self):
        steps, rearranged = day_02_part_2(str_to_list_str("rybryb"))
        assert rearranged == "rrbbyy"
        assert steps == 32

    def test_part2_ex2(self):
        steps, rearranged = day_02_part_2(str_to_list_str("vrvbvg"))
        assert rearranged == "rvvvbg"
        assert steps == 33

    def test_part2_ex3(self):
        steps, _ = day_02_part_2(str_to_list_str("groovyyoyo"))
        assert steps == 55

    def test_part2_ex4(self):
        steps, _ = day_02_part_2(str_to_list_str("roygbvroygbvroygbv"))
        assert steps == 103
