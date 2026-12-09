from dataclasses import dataclass
from itertools import combinations
from typing import Dict, List, Set, Tuple

type Output = int
type TestCase = Tuple[str, Output]

type Pos = Tuple[int, int]
type Trace = Tuple[Pos, Pos]


@dataclass(frozen=True)
class Data:
    unknown: Set[Pos]
    obstructions: Set[Pos]
    traces: Dict[Pos, Trace]
    width: int
    height: int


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


def relation(base: Pos, off: Pos) -> str:
    diff = (off[0] - base[0], off[1] - base[1])
    return {
        (-1, 0): "l",
        (0, -1): "u",
        (0, 1): "d",
        (1, 0): "r",
    }[diff]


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


def cost(traces: Dict[Pos, Trace]) -> int:
    out = 0
    for pos, trace in traces.items():
        x, y = pos
        a, b = trace
        v = price(relation(pos, a) + relation(pos, b))
        pf = 1 + 1000 * x + y
        out += v * pf
    return out


def trace_candidates(data: Data, pos: Pos) -> List[Trace]:
    unknown = data.unknown
    obstructions = data.obstructions
    traces = data.traces

    certain = []
    uncertain = []
    directions = [
        down(pos),
        left(pos),
        right(pos),
        up(pos),
    ]

    for can_pos in directions:
        if can_pos in obstructions:
            pass
        elif can_pos in unknown:
            uncertain.append(can_pos)
        elif can_pos in traces:
            trace = traces[can_pos]
            if pos == trace[0] or pos == trace[1]:
                certain.append(can_pos)
    if len(certain) + len(uncertain) < 2:
        raise Exception
    if len(certain) > 2:
        raise Exception
    n = 2 - len(certain)
    if n == 0:
        return [(certain[0], certain[1])]
    candidates = []
    for combo in combinations(uncertain, n):
        joined = certain + list(combo)
        if len(joined) != 2:
            raise Exception
        candidates.append((joined[0], joined[1]))
    return candidates


def fix_certain_traces(data: Data) -> None:
    unknown = data.unknown
    traces = data.traces
    last_unknown = -1
    while last_unknown != len(unknown):
        last_unknown = len(unknown)
        for pos in list(unknown):
            candidates = trace_candidates(data, pos)
            if len(candidates) == 1:
                traces[pos] = candidates[0]
                unknown.remove(pos)


def find_trace_lines(data: Data) -> Dict[Pos, Pos]:
    seen = set()
    trace_lines = {}
    for pos, trace in data.traces.items():
        ends = []
        if pos in seen:
            continue
        exploring = list(trace)
        while len(exploring) > 0:
            p = exploring.pop()
            if p in seen:
                continue
            seen.add(p)
            if p not in data.traces:
                ends.append(p)
                continue
            a, b = data.traces[p]
            exploring.append(a)
            exploring.append(b)
        if len(ends) != 2:
            raise Exception
        u, v = ends
        trace_lines[u] = v
        trace_lines[v] = u
    return trace_lines


def fix_ouroboros(data: Data):
    data_candidates = {pos: trace_candidates(data, pos) for pos in data.unknown}
    trace_lines = find_trace_lines(data)
    count = 0
    notables = []
    for pos, candidates in data_candidates.items():
        count += len(candidates)
        if pos in trace_lines:
            end = trace_lines[pos]
            for candidate in list(candidates):
                if end in candidate:
                    candidates.remove(candidate)
            if len(candidates) == 1:
                notables.append((pos, candidates[0]))
    for pos, candidate in notables:
        data.traces[pos] = candidate
        data.unknown.remove(pos)


def solve(data: Data) -> Output:
    last = -1
    while len(data.unknown) != last:
        last = len(data.unknown)
        print(last)
        fix_certain_traces(data)
        # print(len(data.unknown))
        if len(data.unknown) > 0:
            fix_ouroboros(data)
            # print(len(data.unknown))
    return cost(data.traces)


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
                    traces[pos] = (up(pos), down(pos))
                elif c == "-":
                    traces[pos] = (left(pos), right(pos))
                elif c == "F":
                    traces[pos] = (down(pos), right(pos))
                elif c == "7":
                    traces[pos] = (down(pos), left(pos))
                elif c == "L":
                    traces[pos] = (up(pos), right(pos))
                elif c == "J":
                    traces[pos] = (up(pos), left(pos))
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
        ("test_0.txt", 662985),
        ("test_1.txt", 50104),
        ("test_2.txt", 2663193),
        ("test_3.txt", 2663193),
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
