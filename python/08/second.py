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


def solve(data: Data, addition: int = 100000000000000) -> Output:
    seed = data.seed
    start = data.start
    length = data.length

    def to_id(n: int, x: int):
        l = len(seed)
        tot = (n * (n - 1)) // 2
        return l + tot + x

    def find_n(id: int):
        n = 0
        while to_id(n + 1, 0) <= id:
            n += 1
        return n

    def find_x(id: int, n: int):
        if n == 0:
            return id
        l = len(seed)
        tot = (n * (n - 1)) // 2
        # x = n - 1 - (id - (l + tot))
        x = n - 2 - (id - (l + tot))
        if x >= n:
            raise Exception
        return x

    def tightened(id: int):
        n = find_n(id)
        x = find_x(id, n)
        # print(id, n, n - x, to_id(n, n - x))
        return n + x

    # print(find_id(1, 0))
    # print(find_id(2, 0))
    # print(find_id(2, 1))
    # print(find_id(3, 0))
    # print(find_id(3, 1))
    # print(find_id(3, 2))
    # print()
    # for i in range(10):
    #     p = len(seed) + i
    #     print(p, find_n(p), find_x(p, find_n(p)))
    # raise Exception

    reference = list(seed)

    n = 1
    i = 0

    # while len(reference) < 1000 * (start + length):
    while len(reference) < (start + length):
        part = list(reversed(letters_from(reference, n, i)))
        reference += part
        i = n
        n += 1

    # z0 = 789
    # # z0 = 807
    # z1 = tightened(z0)
    # z2 = tightened(z1)
    # z3 = tightened(z2)
    # print(z0, z1, z2, z3)
    # print(reference[z0], reference[z1], reference[z2], reference[z3])
    # raise Exception

    # addition = 0
    ids = [addition + start + i - 1 for i in range(length)]
    done = False
    while not done:
        done = True
        print(ids)
        next_ids = []
        for id in ids:
            if id > len(reference):
                done = False
            next_ids.append(tightened(id))
        if not done:
            ids = next_ids

    return "".join([reference[id] for id in ids])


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
        ("test_0.txt", "edebcaac"),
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
