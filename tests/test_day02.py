from day02 import day_02_part_1, day_02_part_2


def test_part1_ex1():
    assert day_02_part_1("obbvb") == 16

def test_part1_ex2():
    assert day_02_part_1("roygbv") == 11

def test_part1_ex3():
    assert day_02_part_1("vbgyor") == 30

def test_part1_ex4():
    assert day_02_part_1("vvvvvv") == 35

def test_part2_ex1():
    steps, rearranged = day_02_part_2("rybryb")
    assert rearranged == "rrbbyy"
    assert steps == 32

def test_part2_ex2():
    steps, rearranged = day_02_part_2("vrvbvg")
    assert rearranged == "rvvvbg"
    assert steps == 33

def test_part2_ex3():
    steps, _ = day_02_part_2("groovyyoyo")
    assert steps == 55

def test_part2_ex4():
    steps, _ = day_02_part_2("roygbvroygbvroygbv")
    assert steps == 103
       