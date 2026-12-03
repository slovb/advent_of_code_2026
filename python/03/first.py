from dataclasses import dataclass
from typing import List, Set, Tuple

type Output = int
type TestCase = Tuple[str, Output]
type Pos = Tuple[int, int]
type Square = Tuple[Pos, Pos, Pos, Pos]


@dataclass(frozen=True)
class Data:
    input: Set[Pos]
    max_x: int
    max_y: int


def validate(candidate: Square):
    p0, p1, p2, p3 = candidate
    if p0[0] != p1[0] or p2[0] != p3[0]:
        return False
    if p0[1] != p2[1] or p1[1] != p3[1]:
        return False
    if p2[0] - p0[0] != p1[1] - p0[1]:
        return False
    return True


def solve(data: Data) -> Output:
    out = 0

    for pos in data.input:
        px, py = pos
        dx, dy = data.max_x - px, data.max_y - py
        for side in range(1, min(dx, dy) + 1):
            pos1 = (px, py + side)
            pos2 = (px + side, py)
            pos3 = (px + side, py + side)
            if any([p not in data.input for p in [pos1, pos2, pos3]]):
                continue
            square = (pos, pos1, pos2, pos3)
            if not validate(square):
                raise Exception
            out += 1
    return out


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        input = set()
        for y, row in enumerate(rows):
            for x, c in enumerate(row):
                if c == "#":
                    input.add((x, y))
        data = Data(input=input, max_x=x, max_y=y)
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
