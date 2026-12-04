from dataclasses import dataclass
from typing import List, Tuple

type Output = int
type TestCase = Tuple[str, Output]


@dataclass(frozen=True)
class Data:
    input: str


def validate(candidate: str, target: str) -> bool:
    for i, c in enumerate(target):
        if c != "?" and c != candidate[i % len(candidate)]:
            return False
    return True


def matches(candidate: str, target: str) -> int:
    out = 0
    for i, c in enumerate(target):
        if c == "?" or c == candidate[i % len(candidate)]:
            out += 1
    return out


def spectrum(target: str) -> List[str]:
    colors = set()
    for c in target:
        if c != "?":
            colors.add(c)
    if len(colors) == 0:
        return ["r"]
    return list(colors)


def partial(target: str) -> str:
    colors = spectrum(target)
    bases = [""]
    while len(bases[0]) < len(target):
        bestCandidates = []
        bestCandidatesMatches = -1
        for c in colors:
            for base in bases:
                for i in range(len(base) + 1):
                    candidate = base[:i] + c + base[i:]
                    m = matches(candidate, target)
                    if m == bestCandidatesMatches:
                        bestCandidates.append(candidate)
                    elif m > bestCandidatesMatches:
                        bestCandidates = [candidate]
                        bestCandidatesMatches = m
                        if bestCandidatesMatches == len(target):
                            return candidate
        print(target, bestCandidates, bestCandidatesMatches, len(bestCandidates[0]))
        bases = bestCandidates
    raise Exception


def solve(data: Data) -> Output:
    out = 0
    target = data.input
    candidate = partial(target)
    out += len(candidate)
    print(target, candidate)
    return out


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        input = "".join(rows)
        data = Data(input=input)
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_1.txt", 16),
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
            # print(f"{filename}   {main(filename)}\n")
    else:
        for f in sys.argv[1:]:
            print(f"{f}:\n{main(f)}\n")
