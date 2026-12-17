from day02 import day_02_part_1


def test_part1_ex1():
    assert day_02_part_1("obbvb") == 16

def test_part1_ex2():
    assert day_02_part_1("roygbv") == 11

def test_part1_ex3():
    assert day_02_part_1("vbgyor") == 30

def test_part1_ex4():
    assert day_02_part_1("vvvvvv") == 35
