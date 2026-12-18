from dataclasses import dataclass
from itertools import combinations

from shared.puzzle_input_utils import read_input_text


@dataclass(frozen=True)
class Tree:
    x: int
    y: int


@dataclass(frozen=True)
class Square:
    p1: tuple[int]
    p2: tuple[int]
    p3: tuple[int]
    p4: tuple[int]


def day_03_part_1(puzzle_input):
    trees = get_trees(puzzle_input)
    tree_pairs = axis_aligned_tree_pairs(trees)
    for aligned_pair in tree_pairs:
        for square in possible_squares(aligned_pair):
            if square.issubset(trees):
                ...
    return 0


def day_03_part_2(puzzle_input):
    return 0


def get_trees(puzzle_input: str) -> set[Tree]:
    trees = set()
    for y, row in enumerate(puzzle_input.splitlines()):
        for x, loc in enumerate(row):
            if loc == "#":
                trees.add(Tree(x, y))
    return trees


def axis_aligned_tree_pairs(trees: set[Tree]):
    """return pairs of trees which are horizontally or vertically aligned"""
    pairs = list(combinations(trees, 2))
    return [(a, b) for a, b in pairs if a.x == b.x or a.y == b.y]


def possible_squares(tree_pair: tuple[Tree]) -> list[Tree]:
    """Given an edge defined by 2 points, return the possible squares it creates"""
    t1, t2 = tree_pair
    if t1.x == t2.x:
        # Vertically aligned
        edge_length = abs(t1.y - t2.y)
        return [
            {t1, t2, Tree(t1.x + edge_length, t1.y), Tree(t2.x + edge_length, t2.y)},
            {t1, t2, Tree(t1.x - edge_length, t1.y), Tree(t2.x - edge_length, t2.y)},
        ]
    elif t1.y == t2.y:
        # Horizontally aligned
        edge_length = abs(t1.x - t2.x)
        return [
            {t1, t2, Tree(t1.x, t1.y + edge_length), Tree(t2.x, t2.y + edge_length)},
            {t1, t2, Tree(t1.x, t1.y - edge_length), Tree(t2.x, t2.y - edge_length)},
        ]


if __name__ == "__main__":
    puzzle_input = read_input_text(3, 1)
    trees = get_trees(puzzle_input)
    print(trees)
    print("Part 1:", day_03_part_1(puzzle_input))
    print("Part 2:", day_03_part_2(puzzle_input))
