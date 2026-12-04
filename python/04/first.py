from dataclasses import dataclass
from itertools import product
from typing import List, Tuple

type Output = int
type TestCase = Tuple[str, Output]


@dataclass(frozen=True)
class Data:
    input: List[str]


def validate(candidate: Tuple[str, ...], target: str) -> bool:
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


def partial(target: str) -> Tuple[str, ...]:
    colors = spectrum(target)
    repeat = 1
    while repeat <= len(target):
        for candidate in product(colors, repeat=repeat):
            if validate(candidate, target):
                return candidate
        repeat += 1
    raise Exception


def solve(data: Data) -> Output:
    out = 0
    for target in data.input:
        candidate = partial(target)
        out += len(candidate)
        print(target, candidate)
    return out


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        input = []
        for row in rows:
            input.append(row)
        data = Data(input=input)
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_0.txt", 16),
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
