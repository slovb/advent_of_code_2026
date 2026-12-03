from dataclasses import dataclass
from itertools import combinations
from typing import List, Tuple

type Output = int
type TestCase = Tuple[str, Output]
type Pos = Tuple[int, int]
type Square = Tuple[Pos, Pos, Pos, Pos]


@dataclass(frozen=True)
class Data:
    input: List[Pos]
    max_x: int
    max_y: int


def validate(candidate: Square, corners: Square):
    p0, p1, p2, p3 = candidate
    if p0[0] != p1[0] or p2[0] != p3[0]:
        return False
    if p0[1] != p2[1] or p1[1] != p3[1]:
        return False
    if p2[0] - p0[0] != p1[1] - p0[1]:
        return False
    # contains corner check
    # c0, c1, c2, c3 = corners
    # return p0 == c0 or p1 == c1 or p2 == c2 or p3 == c3
    return True


def solve(data: Data) -> Output:
    out = 0
    corners = ((0, 0), (0, data.max_y), (data.max_x, 0), (data.max_x, data.max_y))

    if len(data.input) < 4:
        return 0
    elif len(data.input) == 4:
        candidate = (data.input[0], data.input[1], data.input[2], data.input[3])
        return 1 if validate(candidate, corners) else 0

    for candidate in combinations(data.input, 4):
        if validate(candidate, corners):
            print(candidate)
            out += 1
    return out


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        input = []
        for y, row in enumerate(rows):
            for x, c in enumerate(row):
                if c == "#":
                    input.append((x, y))
        data = Data(input=sorted(input), max_x=x, max_y=y)
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_0.txt", 1),
        ("test_1.txt", 1),
        ("test_2.txt", 1),
        ("test_3.txt", 1),
        ("test_4.txt", 2),
        ("test_5.txt", 2),
        ("test_6.txt", 2),
        ("test_7.txt", 2),
        ("test_8.txt", 5),
        ("test_9.txt", 30),
    ]

    if len(sys.argv) < 2:
        has_failed = False
        for filename, value in testcases:
            res = main(filename)
            print(f"{filename}   {str(res)}\n")
            if res != value:
                print("Failed test")
                has_failed = True
        if not has_failed:
            filename = "input.txt"
            print(f"{filename}   {main(filename)}\n")
    else:
        for f in sys.argv[1:]:
            print(f"{f}:\n{main(f)}\n")
