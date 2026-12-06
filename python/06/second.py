from dataclasses import dataclass
from heapq import heappop, heappush
from typing import Dict, List, Set, Tuple

type Id = int
type Pos = Tuple[int, int]
type KnownPos = Tuple[Id, Pos]
type ThreeKnown = Tuple[KnownPos, KnownPos, KnownPos]
type Graph = Dict[Id, List[Id]]
type Output = Pos
type TestCase = Tuple[str, Output]


@dataclass(frozen=True)
class Data:
    input: Graph


def distance(nodeA: Id, nodeB: Id, graph: Graph) -> int:
    out = 0
    visited = set()
    nodes = [nodeA]
    while nodeB not in nodes:
        out += 1
        next_nodes = []
        for at in nodes:
            for candidate in graph[at]:
                if candidate not in visited:
                    next_nodes.append(candidate)
                    visited.add(candidate)
        nodes = next_nodes
    return out


def positions_at_distance(pos: Pos, distance: int) -> Set[Pos]:
    def candidates(position: Pos):
        x, y = position
        return [
            (x - 1, y),
            (x + 1, y),
            (x, y - 1),
            (x, y + 1),
        ]

    i = 0
    visited = set()
    positions = [pos]
    while i < distance:
        i += 1
        next_positions = []
        for p in positions:
            for c in candidates(p):
                if c not in visited:
                    visited.add(c)
                    next_positions.append(c)
        positions = next_positions
    return set(positions)


def candidate_positions(
    node: Id, graph: Graph, known_id: Id, known_pos: Pos
) -> Set[Pos]:
    dst = distance(known_id, node, graph)
    return positions_at_distance(known_pos, dst)


def improve(
    node: Id, graph: Graph, known_id: Id, known_pos: Pos, candidates: Set[Pos]
) -> Set[Pos]:
    return candidates.intersection(
        candidate_positions(node, graph, known_id, known_pos)
    )


def estimate(node: Id, graph: Graph, known_positions: List[KnownPos]) -> Set[Pos]:
    known_id, known_pos = known_positions[0]
    candidates = candidate_positions(node, graph, known_id, known_pos)

    for known_id, known_pos in known_positions[1:]:
        if len(candidates) == 1:
            return candidates
        candidates = improve(node, graph, known_id, known_pos, candidates)
    return candidates


def solve(data: Data, target: Id, known_positions: List[KnownPos]) -> Output:
    graph = data.input
    processed = set([1, 2, 3])
    candidates = estimate(target, graph, known_positions)
    priority: List[Tuple[int, Id]] = []

    def push(id: Id):
        dst = distance(id, target, graph)
        heappush(priority, (dst, id))

    push(1)
    push(2)
    push(3)

    while len(candidates) > 1 and len(priority) > 0:
        _, id = heappop(priority)
        new_neighbours = [n for n in graph[id] if n not in processed]
        for n in new_neighbours:
            processed.add(n)
            positions = estimate(n, graph, known_positions)
            if len(positions) == 0:
                raise Exception
            elif len(positions) > 1:
                continue
            pos = list(positions)[0]
            known_positions.append((n, pos))
            candidates = improve(target, graph, n, pos, candidates)
            push(n)
            print(len(candidates), len(known_positions))
    if len(candidates) == 0:
        raise Exception
    elif len(candidates) == 1:
        return list(candidates)[0]
    raise Exception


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


def main(
    filename: str,
    target: Id = 2026,
    three_known: ThreeKnown = ((1, (47, 30)), (2, (29, 59)), (3, (56, 35))),
) -> Pos:
    return solve(read(filename), target, list(three_known))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_0.txt", (12, 22)),
    ]

    if len(sys.argv) < 2:
        has_failed = False
        for filename, value in testcases:
            res = main(filename, 7, ((1, (11, 20)), (2, (10, 22)), (3, (12, 20))))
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
