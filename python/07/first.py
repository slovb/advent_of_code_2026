from dataclasses import dataclass
from typing import Dict, List, Tuple

type Key = str
type Pos = Tuple[int, int]
type Output = Pos
type TestCase = Tuple[str, Output]


@dataclass(frozen=True)
class Data:
    known: Dict[Key, Pos]
    relative: Dict[Key, Tuple[Key, int, int]]
    between: Dict[Key, Tuple[Key, Key]]


def solve(data: Data, target: str = "SHOVEL") -> Output:
    known = data.known
    relative = data.relative
    between = data.between
    while target not in known:
        for key in list(relative.keys()):
            rel_key, x, y = relative[key]
            if rel_key in known:
                x += known[rel_key][0]
                y += known[rel_key][1]
                known[key] = (x, y)
                relative.pop(key)
        for key in list(between.keys()):
            bet_a, bet_b = between[key]
            if bet_a in known and bet_b in known:
                x = (known[bet_a][0] + known[bet_b][0]) // 2
                y = (known[bet_a][1] + known[bet_b][1]) // 2
                known[key] = (x, y)
                between.pop(key)
    return known[target]


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        known = {}
        relative = {}
        between = {}
        for row in rows:
            parts = row.split(" ")
            key = parts[0]
            if parts[2] == "at":
                x, y = parts[3].split(",")
                known[key] = (int(x), int(y))
            elif parts[2] == "between":
                between[key] = (parts[3], parts[5])
            else:
                x, y = parts[2].split(",")
                relative[key] = (parts[4], int(x), int(y))
        data = Data(known=known, relative=relative, between=between)
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_0.txt", (10185, 13797)),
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
