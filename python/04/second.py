from dataclasses import dataclass
from typing import List, Tuple

type Output = int
type TestCase = Tuple[str, Output]


@dataclass(frozen=True)
class Data:
    input: str


def matches(candidate: str, target: str) -> int:
    out = 0
    for i, c in enumerate(target):
        if c == "?" or c == candidate[i % len(candidate)]:
            out += 1
    return out


def suggest(questionable_candiate: str, target: str) -> str:
    candidate = []
    step = len(questionable_candiate)
    for i, c in enumerate(questionable_candiate):
        if c != "?":
            candidate.append(c)
            continue
        p = i
        while True:
            if p >= len(target):
                candidate.append("!")
                break
            elif target[p] != "?":
                candidate.append(target[p])
                break
            p += step
    return "".join(candidate)


def partial(target: str) -> int:
    for i in range(1, len(target) + 1):
        candidate = suggest(target[:i], target)
        m = matches(candidate, target)
        print(m, len(candidate), candidate)
        if m == len(target):
            return i
    raise Exception


def solve(data: Data) -> Output:
    return partial(data.input)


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
            print(f"{filename}   {main(filename)}\n")
    else:
        for f in sys.argv[1:]:
            print(f"{f}:\n{main(f)}\n")
