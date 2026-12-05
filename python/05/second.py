from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Tuple

type Output = int
type TestCase = Tuple[str, Output]


class State:
    display: List[int]

    def __init__(self, value: int = 0):
        self.set(value)

    def is_zero(self) -> bool:
        return len(self.display) == 1 and self.display[0] == 0

    def append(self, value: int) -> None:
        if self.is_zero():
            self.display[0] = value
        else:
            self.display.append(value)

    def backspace(self) -> None:
        self.display.pop()
        if len(self.display) == 0:
            self.display = [0]

    def as_num(self) -> int:
        out = 0
        for n in self.display:
            out = out * 10 + n
        return out

    def set(self, value: int) -> None:
        lazy = list(map(int, str(value)))
        self.display = lazy


class Op(ABC):
    @abstractmethod
    def action(self, state: State) -> None:
        """Do the thing"""


class NopOp(Op):

    def action(self, state: State) -> None:
        pass

    def __repr__(self):
        return "[nop]"


class ValOp(Op):
    value: int

    def __init__(self, value):
        self.value = value

    def action(self, state: State) -> None:
        state.append(self.value)

    def __repr__(self):
        return f"[{self.value}]"


class MulOp(Op):
    value: int

    def __init__(self, value):
        self.value = value

    def action(self, state: State) -> None:
        state.set(self.value * state.as_num())

    def __repr__(self):
        return f"[*{self.value}]"


class DivOp(Op):
    value: int

    def __init__(self, value):
        self.value = value

    def action(self, state: State) -> None:
        state.set(state.as_num() // self.value)

    def __repr__(self):
        return f"[/{self.value}]"


class RepOp(Op):
    valueFrom: int
    valueTo: int

    def __init__(self, valueFrom: int, valueTo: int):
        self.valueFrom = valueFrom
        self.valueTo = valueTo

    def action(self, state: State) -> None:
        for i, v in enumerate(state.display):
            if v == self.valueFrom:
                state.display[i] = self.valueTo

    def __repr__(self):
        return f"[{self.valueFrom}->{self.valueTo}]"


class OctOp(Op):
    def action(self, state: State) -> None:
        hacky = int(str(oct(state.as_num()))[2:])
        state.set(hacky)

    def __repr__(self):
        return "[oct]"


class BkspOp(Op):
    def action(self, state: State) -> None:
        state.backspace()

    def __repr__(self):
        return "[bksp]"


@dataclass(frozen=True)
class Data:
    input: List[Op]


def solve(data: Data) -> Output:
    results = set([0])
    type Path = Tuple[List[Op], State]
    paths: List[Path] = [([NopOp()], State())]

    while len(paths) > 0:
        next_paths: List[Path] = []
        for ops, state in paths:
            n = state.as_num()
            for op in data.input:
                next_state = State(n)
                op.action(next_state)
                m = next_state.as_num()
                if m < 10**4 and m not in results:
                    results.add(m)
                    next_paths.append((ops + [op], next_state))
                    print(f"{m}\t{'\t'.join(list(map(str, ops + [op])))}")
        paths = next_paths
    return sum(results)


def read(filename) -> Data:
    def parse_op(op: str) -> Op:
        if op == "oct":
            return OctOp()
        elif op == "bksp":
            return BkspOp()
        elif op[0] == "*":
            return MulOp(int(op[1:]))
        elif op[0] == "/":
            return DivOp(int(op[1:]))
        elif op.isalnum():
            return ValOp(int(op))
        a, b = op.split("->")
        return RepOp(int(a), int(b))

    with open(filename, "r") as f:
        rows = [row.rstrip() for row in f.readlines()]
        input: List[Op] = []
        for row in rows:
            for button in row.split(" "):
                inner = button[1:-1]
                input.append(parse_op(inner))
        data = Data(input=input)
        return data


def main(filename):
    return solve(read(filename))


if __name__ == "__main__":
    import sys

    testcases: List[TestCase] = [
        ("test_0.txt", 35332647),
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
