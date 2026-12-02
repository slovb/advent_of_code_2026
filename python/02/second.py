from dataclasses import dataclass
from itertools import permutations
from typing import List, Tuple

type Input = List[str]
type Output = int
type TestCase = Tuple[str, Output]

waypoints = list("roygbv")


@dataclass(frozen=True)
class Data:
    input: Input


def calc(candidate: Input):
    out = 0
    for c in candidate:
        out += 1
        while waypoints[out % len(waypoints)] != c:
            out += 1
    return out


def solve(data: Data) -> Output:
    count = {}
    for c in data.input:
        if c not in count:
            count[c] = 0
        count[c] += 1

    out = 0
    for order in permutations(waypoints):
        candidate = []

        for o in order:
            if o not in count:
                continue
            candidate += [o] * count[o]
        val = calc(candidate)
        if val > out:
            out = val
            # print(out, candidate)
    return out


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        data = Data(list(rows[0]))
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_4.txt", 32),
        ("test_5.txt", 33),
        ("test_6.txt", 55),
        ("test_7.txt", 103),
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
