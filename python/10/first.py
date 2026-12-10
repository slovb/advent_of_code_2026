from dataclasses import dataclass
from typing import List, Set, Tuple

type Output = int
type TestCase = Tuple[str, Output]

type Pos = Tuple[int, int]
type Robots = List[Pos]
type Shelters = Set[Pos]
type Region = Tuple[Set[Pos], Robots, Shelters]


@dataclass(frozen=True)
class Data:
    input: List[Region]


def up(pos: Pos) -> Pos:
    x, y = pos
    return (x, y - 1)


def down(pos: Pos) -> Pos:
    x, y = pos
    return (x, y + 1)


def left(pos: Pos) -> Pos:
    x, y = pos
    return (x - 1, y)


def right(pos: Pos) -> Pos:
    x, y = pos
    return (x + 1, y)


def steps_to_shelter(robot: Pos, positions: Set[Pos], shelters: Shelters):
    seen = set()
    state = [(0, robot)]
    while len(state) > 0:
        count, pos = state.pop(0)
        if pos in seen:
            continue
        seen.add(pos)
        if pos in shelters:
            print(count)
            return count
        candidates = [up(pos), down(pos), left(pos), right(pos)]
        for candidate in candidates:
            if candidate not in positions:
                continue
            if candidate in seen:
                continue
            state.append((count + 1, candidate))
    raise Exception


def solve(data: Data) -> Output:
    out = 1
    for region in data.input:
        positions, robots, shelters = region
        count = 0
        for robot in robots:
            count += steps_to_shelter(robot, positions, shelters)
        out *= count
    return out


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        input = []
        positions: Set[Pos] = set()
        robots: Robots = []
        shelters: Shelters = set()
        for y, row in enumerate(rows):
            if row == "":
                input.append((positions, robots, shelters))
                positions = set()
                robots = []
                shelters = set()
            for x, c in enumerate(row):
                if c == "#":
                    continue
                pos = (x, y)
                positions.add(pos)
                if c == "@":
                    robots.append(pos)
                if c == "S":
                    shelters.add(pos)
        input.append((positions, robots, shelters))
        data = Data(input=input)
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_0.txt", 48384),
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
