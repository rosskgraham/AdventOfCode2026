import pytest

from day03 import (
    axis_aligned_tree_pairs,
    day_03_part_1,
    day_03_part_2,
    get_trees,
    possible_squares,
)
from shared.puzzle_input_utils import read_input_text


@pytest.mark.parametrize(
    "example_file,expected",
    [
        pytest.param(1, 1, id="Example 1"),
        pytest.param(2, 1, id="Example 2"),
        pytest.param(3, 1, id="Example 3"),
        pytest.param(4, 1, id="Example 4"),
        pytest.param(5, 2, id="Example 5"),
        pytest.param(6, 2, id="Example 6"),
        pytest.param(7, 2, id="Example 7"),
        pytest.param(8, 2, id="Example 8"),
        pytest.param(9, 5, id="Example 9"),
        pytest.param(10, 30, id="Example 10"),
    ],
)
class TestPart1:
    def test_part1_examples(self, example_file: int, expected: int):
        puzzle_input = read_input_text(example_file)
        assert day_03_part_1(puzzle_input) == expected


class TestShared:
    def test_tree_list(self):
        puzzle_input = read_input_text(3, 1)
        assert get_trees(puzzle_input) == {(0, 0), (4, 0), (0, 4), (4, 4)}

    def test_axis_aligned_tree_pairs(self):
        puzzle_input = read_input_text(3, 1)
        trees = get_trees(puzzle_input)
        # print(axis_aligned_tree_pairs(trees))
        assert axis_aligned_tree_pairs(trees) == [
            ((4, 4), (4, 0)),
            ((4, 4), (0, 4)),
            ((4, 0), (0, 0)),
            ((0, 4), (0, 0)),
        ]

    def test_possible_squares(self):
        puzzle_input = read_input_text(3, 1)
        trees = get_trees(puzzle_input)
        trees = axis_aligned_tree_pairs(trees)
        possible = set()
        for pair in trees:
            for square in possible_squares(pair):
                possible = possible.union(tuple(square))
        print(possible)
        assert len(possible) == 5
