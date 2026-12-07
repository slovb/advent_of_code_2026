from dataclasses import dataclass
from typing import Dict, List, Set, Tuple

type Key = str
type Pos = Tuple[int, int]
type Known = Dict[Key, Pos]
type Relative = Dict[Key, List[Tuple[Key, int, int]]]
type Between = Set[Tuple[Key, Key, Key]]
type Output = Pos
type TestCase = Tuple[str, Output]


@dataclass(frozen=True)
class Data:
    known: Known
    relative: Relative
    between: Between


def subset_spam(data: Data, target: Key, seen: Set[Key] = set()) -> None:
    if target in seen:
        return
    seen.add(target)
    if target in data.known:
        pos = data.known[target]
        print(f"{target} at {pos}")
    if target in data.relative:
        for rel in data.relative[target]:
            key, x, y = rel
            print(f"{target} is {(x, y)} from {key}")
            subset_spam(data, key, seen)
    for between in data.between:
        if target == between[0] or target == between[1] or target == between[2]:
            key, bet_a, bet_b = between
            print(f"{key} is between {bet_a} and {bet_b}")
            subset_spam(data, bet_a, seen)
            subset_spam(data, bet_b, seen)


def solve(data: Data, target: str = "X") -> Output:
    known = data.known
    relative = data.relative
    between = data.between
    limit = -1
    while target not in known and len(known) != limit:
        limit = len(known)
        for key in list(relative.keys()):
            if key in known:
                relative.pop(key)
                continue
            for rel in list(relative[key]):
                rel_key, x, y = rel
                if rel_key in known:
                    x += known[rel_key][0]
                    y += known[rel_key][1]
                    known[key] = (x, y)
        for bet in list(between):
            key, bet_a, bet_b = bet
            if key in known:
                x, y = known[key]
                if bet_a not in known and bet_b in known:
                    ox, oy = known[bet_b]
                    dx = x - ox
                    dy = y - oy
                    known[bet_a] = (x + dx, y + dy)
                elif bet_b not in known and bet_a in known:
                    ox, oy = known[bet_a]
                    dx = x - ox
                    dy = y - oy
                    known[bet_b] = (x + dx, y + dy)
                if bet_a in known and bet_b in known:
                    between.remove(bet)
                continue
            if bet_a in known and bet_b in known:
                x = (known[bet_a][0] + known[bet_b][0]) // 2
                y = (known[bet_a][1] + known[bet_b][1]) // 2
                known[key] = (x, y)
    if target not in known:
        print(limit)
        subset_spam(data, target)
        # print()
        # print(relative)
        # print()
        # print(between)
        raise Exception
    return known[target]


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        known: Known = {}
        relative: Relative = {}
        between: Between = set()
        for row in rows:
            parts = row.split(" ")
            key = parts[0]
            if parts[2] == "at":
                x, y = parts[3].split(",")
                known[key] = (int(x), int(y))
            elif parts[2] == "between":
                bet_a, bet_b = parts[3], parts[5]
                between.add((key, bet_a, bet_b))
            else:
                x, y = parts[2].split(",")
                rel_key = parts[4]
                if key not in relative:
                    relative[key] = []
                if rel_key not in relative:
                    relative[rel_key] = []
                relative[key].append((rel_key, int(x), int(y)))
                relative[rel_key].append((key, -int(x), -int(y)))
        data = Data(known=known, relative=relative, between=between)
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = []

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
