from dataclasses import dataclass
from typing import Dict, List, Set, Tuple

type Output = int
type TestCase = Tuple[str, Output]

type Pos = Tuple[int, int]
type Trace = Tuple[int, Pos, Pos]


@dataclass(frozen=True)
class Data:
    unknown: Set[Pos]
    obstructions: Set[Pos]
    traces: Dict[Pos, Trace]
    width: int
    height: int


def cost(traces: Dict[Pos, Trace]) -> int:
    out = 0
    for pos, trace in traces.items():
        x, y = pos
        v, _, _ = trace
        pf = 1 + 1000 * x + y
        out += v * pf
    return out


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


def price(combo: str) -> int:
    combo = "".join(sorted(combo))
    if combo == "du":
        return 2
    elif combo == "lr":
        return 3
    elif combo == "dr":
        return 5
    elif combo == "dl":
        return 7
    elif combo == "ru":
        return 11
    elif combo == "lu":
        return 13
    raise Exception


def solve(data: Data) -> Output:
    unknown = data.unknown
    obstructions = data.obstructions
    traces = data.traces

    last_unknown = -1
    while last_unknown != len(unknown):
        last_unknown = len(unknown)
        for pos in list(unknown):
            certain = []
            uncertain = []
            candidates = [
                ("d", down(pos)),
                ("l", left(pos)),
                ("r", right(pos)),
                ("u", up(pos)),
            ]
            for name, can_pos in candidates:
                if can_pos in obstructions:
                    pass
                elif can_pos in unknown:
                    uncertain.append((name, can_pos))
                elif can_pos in traces:
                    trace = traces[can_pos]
                    if pos == trace[1] or pos == trace[2]:
                        certain.append((name, can_pos))
            if len(certain) + len(uncertain) == 2:
                certain += uncertain
            if len(certain) > 2:
                raise Exception
            if len(certain) == 2:
                a, b = certain
                traces[pos] = (price(a[0] + b[0]), a[1], b[1])
                unknown.remove(pos)
    return cost(traces)


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        unknown: Set[Pos] = set()
        obstructions: Set[Pos] = set()
        traces: Dict[Pos, Trace] = {}
        for y, row in enumerate(rows):
            for x, c in enumerate(row):
                pos = (x, y)
                if c == "#":
                    obstructions.add(pos)
                elif c == ".":
                    unknown.add(pos)
                elif c == "|":
                    traces[pos] = (2, up(pos), down(pos))
                elif c == "-":
                    traces[pos] = (3, left(pos), right(pos))
                elif c == "F":
                    traces[pos] = (5, down(pos), right(pos))
                elif c == "7":
                    traces[pos] = (7, down(pos), left(pos))
                elif c == "L":
                    traces[pos] = (11, up(pos), right(pos))
                elif c == "J":
                    traces[pos] = (13, up(pos), left(pos))
                else:
                    raise Exception

        data = Data(
            unknown=unknown,
            obstructions=obstructions,
            traces=traces,
            width=x + 1,
            height=y + 1,
        )
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_0.txt", 290521),
        ("test_1.txt", 50104),
        ("test_2.txt", 1853455),
        ("test_3.txt", 1853455),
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
