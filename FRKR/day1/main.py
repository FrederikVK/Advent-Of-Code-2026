from collections import Counter
from math import prod

TEST_ID_LIST = [
    57,
    57,
    55,
    57,
    76,
    78,
    57,
    45,
    43,
    78,
    43,
    76,
    43,
    78,
    57,
    45,
    57,
    76,
    43,
    43,
    76,
]

with open("FRKR/day1/input.txt", encoding='utf-8') as file:
    input = file.read()
    ID_LIST = [int(x) for x in input.splitlines()]


def most_common_3_prod(id_list: list[int]) -> int:
    key_vals = Counter(id_list).most_common(3)
    return prod([x[0] for x in key_vals])

def least_common_3_prod(id_list: list[int]) -> int:
    key_vals = Counter(id_list).most_common()[-3:]
    return prod([x[0] for x in key_vals])

if __name__ == "__main__":
    assert most_common_3_prod(TEST_ID_LIST) == 186276
    print(most_common_3_prod(ID_LIST))
    assert least_common_3_prod(TEST_ID_LIST) == 193050
    print(least_common_3_prod(ID_LIST))