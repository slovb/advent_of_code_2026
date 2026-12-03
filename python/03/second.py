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


def manhattan(pos_a: Pos, pos_b: Pos) -> int:
    return abs(pos_b[0] - pos_a[0]) + abs(pos_b[1] - pos_a[1])


def validate(candidate: Square):
    p0, p1, p2, p3 = candidate
    return (
        manhattan(p0, p1) == manhattan(p1, p3) == manhattan(p3, p2) == manhattan(p2, p0)
    )


def solve(data: Data) -> Output:
    out = 0

    for pos in data.input:
        px, py = pos
        dx, dy = data.max_x - px, data.max_y - py
        # SKETCH  *x.P1..y..*
        # SKETCH  .         .
        # SKETCH  .         x
        # SKETCH -y         .
        # SKETCH  .         .
        # SKETCH  .        P2
        # SKETCH P0         .
        # SKETCH  .         .
        # SKETCH -x         y
        # SKETCH  .         .
        # SKETCH  .         .
        # SKETCH  *-y.P3.-x.*
        for sx in range(1, min(dx, dy) + 1):
            for sy in range(0, min(py, dx) + 1):
                if sx + sy > dx:
                    continue
                pos1 = (px + sx, py - sy)
                pos2 = (pos1[0] + sy, pos1[1] + sx)
                pos3 = (pos2[0] - sx, pos2[1] + sy)
                if any([p not in data.input for p in [pos1, pos2, pos3]]):
                    continue
                ordered = sorted([pos, pos1, pos2, pos3])
                square = (ordered[0], ordered[1], ordered[2], ordered[3])
                if not validate(square):
                    print(square)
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
        ("test_10.txt", 1),
        ("test_11.txt", 1),
        ("test_12.txt", 1),
        ("test_13.txt", 1),
        ("test_14.txt", 6),
        ("test_15.txt", 6),
        ("test_16.txt", 5),
        ("test_17.txt", 196),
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
