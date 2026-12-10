import heapq
from dataclasses import dataclass
from typing import Dict, List, Set, Tuple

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


def manhattan(pos_a: Pos, pos_b: Pos) -> int:
    return abs(pos_a[0] - pos_b[0]) + abs(pos_a[1] - pos_b[1])


def steps_to_shelter(region: Region):
    walkable, robots, shelters = region
    shelters_in_order = sorted(list(shelters))
    start_in_order = tuple(sorted(robots))

    def greatest_distance(candidate: Tuple[Pos, ...]) -> int:
        distances = [
            manhattan(candidate[i], shelters_in_order[i]) for i in range(len(candidate))
        ]
        return max(distances)

    def heuristic(candidate: Tuple[Pos, ...]) -> int:
        distances = [
            manhattan(candidate[i], shelters_in_order[i])
            - manhattan(candidate[i], start_in_order[i])
            for i in range(len(candidate))
        ]
        return sum(distances)

    seen: Dict[Tuple[Pos, ...], int] = {}
    state: List[Tuple[int, int, Tuple[Pos, ...]]] = []
    heapq.heappush(
        state, (greatest_distance(tuple(sorted(robots))), 0, tuple(sorted(robots)))
    )
    best_count = None
    while len(state) > 0:
        _, count, positions = heapq.heappop(state)
        if best_count is not None and (
            count >= best_count or count + greatest_distance(positions) > best_count
        ):
            continue
        if positions in seen and seen[positions] <= count:
            continue
        seen[positions] = count
        if all([pos in shelters for pos in positions]):
            best_count = count
            continue
        candidates = [
            tuple([up(pos) if up(pos) in walkable else pos for pos in positions]),
            tuple([down(pos) if down(pos) in walkable else pos for pos in positions]),
            tuple([left(pos) if left(pos) in walkable else pos for pos in positions]),
            tuple([right(pos) if right(pos) in walkable else pos for pos in positions]),
        ]
        for candidate in candidates:
            if candidate == positions:
                continue
            if candidate in seen and seen[candidate] < count:
                continue
            heapq.heappush(
                state, (count + 1 + greatest_distance(candidate), count + 1, candidate)
            )
            # heapq.heappush(
            #     state, (count + 1 + heuristic(candidate), count + 1, candidate)
            # )
    print(best_count)
    return best_count


def solve(data: Data) -> Output:
    out = 1
    for region in data.input:
        out *= steps_to_shelter(region)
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
        ("test_0.txt", 21 * 16 * 34),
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
