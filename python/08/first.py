from dataclasses import dataclass
from typing import List, Tuple

type Output = str
type TestCase = Tuple[str, Output]


@dataclass(frozen=True)
class Data:
    seed: str
    start: int
    length: int


def letters_from(text: List[str], n: int, i: int) -> List[str]:
    out = []
    l = len(text)
    for _ in range(n):
        out.append(text[i % l])
        i += 1
    return out


def solve(data: Data) -> Output:
    seed = data.seed
    out = list(seed)

    n = 1
    i = 0

    while len(out) < data.start + data.length:
        part = list(reversed(letters_from(out, n, i)))
        print("".join(part))
        out += part
        i = n
        n += 1

    return "".join(out[data.start - 1 : data.start + data.length - 1])


def read(filename) -> Data:
    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        seed = rows[0].split(" ")[-1]
        start = int(rows[1].split(" ")[-1])
        length = int(rows[2].split(" ")[-1])
        data = Data(seed=seed, start=start, length=length)
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_0.txt", "dceacbed"),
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
