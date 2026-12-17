from shared.puzzle_input_utils import list_str_to_int, read_input_text


def most_common(numbers: list[int], n: int, reverse: bool = False) -> list[int]:
    """Return an ascending list of lenghth n of the most common mumbers in a list"""
    counter = {}
    for num in numbers:
        if num in counter:
            counter[num] += 1
        else:
            counter[num] = 1
    top_3 = sorted(counter.items(), key=lambda n: n[1], reverse=not reverse)[:n]
    return sorted([n[0] for n in top_3])


def day_01_part_1(puzzle_input) -> int:
    top_3 = most_common(puzzle_input, 3)
    return top_3[0] * top_3[1] * top_3[2]


def day_01_part_2(puzzle_input) -> int:
    top_3 = most_common(puzzle_input, 3, reverse=True)
    return top_3[0] * top_3[1] * top_3[2]


if __name__ == "__main__":
    puzzle_input = read_input_text(1).splitlines()
    puzzle_input = list_str_to_int(puzzle_input)
    print(day_01_part_1(puzzle_input))
    print(day_01_part_2(puzzle_input))
