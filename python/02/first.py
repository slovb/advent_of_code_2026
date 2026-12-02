from dataclasses import dataclass
from typing import List, Tuple

type Input = List[str]
type Output = int
type TestCase = Tuple[str, Output]

waypoints = list("roygbv")


@dataclass(frozen=True)
class Data:
    input: Input


def solve(data: Data) -> Output:
    out = 0
    for c in data.input:
        out += 1
        while waypoints[out % len(waypoints)] != c:
            out += 1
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
        ("test_0.txt", 16),
        ("test_1.txt", 11),
        ("test_2.txt", 30),
        ("test_3.txt", 35),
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
