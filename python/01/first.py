from dataclasses import dataclass
from typing import List, Tuple

type Input = int
type Output = int
type TestCase = Tuple[str, Output]


@dataclass(frozen=True)
class Data:
    input: List[Input]


def solve(data: Data) -> Output:
    out = 0
    count = {}
    for i in data.input:
        if i not in count:
            count[i] = 0
        count[i] += 1

    collect = []
    for i, j in count.items():
        collect.append((j, i))

    collect.sort()
    print(collect)
    out = collect[-1][1] * collect[-2][1] * collect[-3][1]
    return out


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        input = []
        for row in rows:
            input.append(int(row))
        data = Data(input=input)
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_0.txt", 186276),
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
