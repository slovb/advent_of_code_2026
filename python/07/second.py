from dataclasses import dataclass
from typing import Dict, List, Set, Tuple

type Key = str
type Pos = Tuple[int, int]
type Diff = Tuple[int, int]
type Known = Dict[Key, Pos]
type Relative = Dict[Tuple[Key, Key], Diff]
type Between = Set[Tuple[Key, Key, Key]]
type Output = Pos
type TestCase = Tuple[str, Output]


@dataclass(frozen=True)
class Data:
    known: Known
    relative: Relative
    between: Between


logged = set()


def log_unique(text: str) -> None:
    logged.add(text)


def subset_spam(data: Data, target: Key, seen: Set[Key] = set()) -> None:
    if target in seen:
        return
    seen.add(target)

    def que(key: str):
        # return f"{key}\033[91m!\033[0m" if key in data.known else key
        return key

    if target in data.known:
        pos = data.known[target]
        log_unique(f"{que(target)} at {pos}")
    for key_pair in data.relative.keys():
        if key_pair[0] == target:
            key = key_pair[1]
            x, y = data.relative[key_pair]
            log_unique(f"{que(target)} is {(x, y)} from {que(key)}")
            subset_spam(data, key, seen)
        if key_pair[1] == target:
            key = key_pair[0]
            x, y = data.relative[key_pair]
            log_unique(f"{que(key)} is {(x, y)} from {que(target)}")
            subset_spam(data, key, seen)
    for between in data.between:
        if target == between[0] or target == between[1] or target == between[2]:
            key, bet_a, bet_b = between
            log_unique(f"{que(key)} is between {que(bet_a)} and {que(bet_b)}")
            subset_spam(data, key, seen)
            subset_spam(data, bet_a, seen)
            subset_spam(data, bet_b, seen)


def solve(data: Data, target: str = "X") -> Output:
    known = data.known
    relative = data.relative
    between = data.between
    equivalent: Set[Tuple[Key, Key]] = set()
    limit = -1
    remove_used = True

    def simplify_relatives():
        for key_pair in list(relative.keys()):
            key, rel_key = key_pair
            if key in known and remove_used:
                relative.pop(key_pair)
                continue
            x, y = relative[(key, rel_key)]
            if rel_key in known:
                x += known[rel_key][0]
                y += known[rel_key][1]
                known[key] = (x, y)

    def simplify_betweens():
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
                if bet_a in known and bet_b in known and remove_used:
                    between.remove(bet)
            elif bet_a in known and bet_b in known:
                x = (known[bet_a][0] + known[bet_b][0]) // 2
                y = (known[bet_a][1] + known[bet_b][1]) // 2
                known[key] = (x, y)

    def simplify_combines():
        for bet in list(between):
            key, bet_a, bet_b = bet
            for _ in range(2):
                if (bet_a, key) in relative and (key, bet_b) not in relative:
                    relative[(key, bet_b)] = relative[(bet_a, key)]
                    raise Exception  # Dead end?
                if (key, bet_a) in relative and (bet_b, key) not in relative:
                    relative[(bet_b, key)] = relative[(key, bet_a)]
                    raise Exception  # Dead end?
                if (bet_a, bet_b) in relative:
                    d2 = relative[(bet_a, bet_b)]
                    d = (d2[0] // 2, d2[1] // 2)
                    if (bet_a, key) not in relative:
                        relative[(bet_a, key)] = d
                        raise Exception  # Dead end?
                    if (key, bet_b) not in relative:
                        relative[(key, bet_b)] = d
                        raise Exception  # Dead end?
                bet_a, bet_b = bet_b, bet_a

    def simplify_inference():
        for a_pair in list(relative.keys()):
            bps = [kp for kp in relative if a_pair[1] == kp[0] and a_pair[0] != kp[1]]
            for b_pair in bps:
                key_a, _ = a_pair
                _, key_b = b_pair
                da = relative[a_pair]
                db = relative[b_pair]
                dab = (da[0] + db[0], da[1] + db[1])
                if dab == (0, 0):
                    equivalent.add((key_a, key_b))
                    equivalent.add((key_b, key_a))
                    continue
                if (key_a, key_b) not in relative:
                    relative[(key_a, key_b)] = dab
                dba = (-dab[0], -dab[1])
                if (key_b, key_a) not in relative:
                    relative[(key_b, key_a)] = dba

    def bloat():
        for pair_a in list(relative.keys()):
            val_a = relative[pair_a]
            for pair_b in list(relative.keys()):
                if pair_b == pair_a:
                    continue
                val_b = relative[pair_b]
                if val_a == val_b and pair_a[1] == pair_b[0]:
                    between.add((pair_a[1], pair_a[0], pair_b[1]))
                    between.add((pair_a[1], pair_b[1], pair_a[0]))

    def simplify_bridges():
        for bet_u in list(between):
            b, a, c = bet_u
            for bet_v in list(between):
                if bet_u == bet_v:
                    continue
                y, x, z = bet_v
                if (
                    b == x
                    and c == y
                    and a != z
                    and (a, z) in relative
                    and (b, c) not in relative
                ):
                    d3 = relative[(a, z)]
                    d = (d3[0] // 3, d3[1] // 3)
                    relative[(b, c)] = d
                    raise Exception  # Dead end?

    def transform_equivalences():
        for a, b in sorted(list(equivalent)):
            if a in known and b not in known:
                known[b] = known[a]
            for pair in list(relative.keys()):
                c, d = pair
                if c == a:
                    v = relative[pair]
                    if (b, d) not in relative:
                        relative[(b, d)] = v
                    if (d, b) not in relative:
                        relative[(b, d)] = (-v[0], -v[1])
                if d == a:
                    v = relative[pair]
                    if (c, b) not in relative:
                        relative[(c, b)] = v
                    if (b, c) not in relative:
                        relative[(b, c)] = (-v[0], -v[1])
            for bet in list(between):
                key, bet_a, bet_b = bet
                if key == a:
                    between.add((b, bet_a, bet_b))
                if bet_a == a:
                    between.add((key, b, bet_b))
                if bet_b == a:
                    between.add((key, bet_a, b))

    count = 0
    while target not in known and count < 10:
        if limit == len(known):
            count += 1
        else:
            count = 0
        limit = len(known)
        print(limit)
        simplify_relatives()
        simplify_betweens()
        simplify_combines()
        simplify_inference()
        bloat()
        simplify_bridges()
        transform_equivalences()

    if target not in known:
        subset_spam(data, target)
        print()
        print("\n".join(sorted(list(logged))))
        # print("\n".join(list(logged)))
        print()
        print(len(known), len(relative), len(between))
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
                between.add((key, bet_b, bet_a))
            else:
                x, y = parts[2].split(",")
                rel_key = parts[4]
                relative[(key, rel_key)] = (int(x), int(y))
                relative[(rel_key, key)] = (-int(x), -int(y))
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
