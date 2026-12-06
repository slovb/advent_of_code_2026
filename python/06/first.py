from dataclasses import dataclass
from typing import Dict, List, Tuple

type Id = int
type Graph = Dict[Id, List[Id]]
type Output = Id
type TestCase = Tuple[str, Output]


@dataclass(frozen=True)
class Data:
    input: Graph


def calc(node: Id, graph: Graph) -> int:
    out = 0
    visited = set()
    nodes = [node]
    while len(nodes) > 0:
        out += 1
        next_nodes = []
        for at in nodes:
            for candidate in graph[at]:
                if candidate not in visited:
                    next_nodes.append(candidate)
                    visited.add(candidate)
        nodes = next_nodes
    return out


def solve(data: Data) -> Output:
    graph = data.input
    out = list(graph.keys())[0]
    least = calc(out, graph)
    for node in graph.keys():
        val = calc(node, graph)
        print(node, val)
        if val < least:
            out = node
            least = val
    return out


def read(filename) -> Data:
    input: Graph = {}

    def connect(a: Id, b: Id) -> None:
        if a not in input:
            input[a] = []
        if b not in input:
            input[b] = []
        input[a].append(b)
        input[b].append(a)

    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        for row in rows:
            a, bs = row.split("-")
            for b in bs.split(","):
                connect(int(a), int(b))
        data = Data(input=input)
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_0.txt", 6),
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
