from shared.puzzle_input_utils import read_input_text, str_to_list_str

position_instruction_map = {
    "r": {"r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5},
    "o": {"r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4},
    "y": {"r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3},
    "g": {"r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2},
    "b": {"r": 2, "o": 3, "y": 4, "g": 5, "b": 6, "v": 1},
    "v": {"r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6},
}


def day_02_part_1(puzzle_input: list[str]):
    pointer = "r"
    moves = 0
    for c in puzzle_input:
        moves += position_instruction_map[pointer][c]
        pointer = c
    return moves


def day_02_part_2(puzzle_input: list[str]):
    pointer = "r"
    rearranged = []
    total_moves = 0
    while puzzle_input:
        next_instruction, moves = max(
            [
                (k, v)
                for k, v in position_instruction_map[pointer].items()
                if k in puzzle_input
            ],
            key=lambda x: x[1],
        )
        remove_ix = puzzle_input.index(next_instruction)
        pointer = puzzle_input.pop(remove_ix)
        total_moves += moves
        rearranged.append(next_instruction)
    return total_moves, "".join(rearranged)


if __name__ == "__main__":
    puzzle_input = str_to_list_str(read_input_text(2))
    print("Part 1:", day_02_part_1(puzzle_input))
    print("Part 2:", day_02_part_2(puzzle_input)[0])
