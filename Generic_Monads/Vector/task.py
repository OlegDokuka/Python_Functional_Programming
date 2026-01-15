from typing import Callable


def plus(v1: 'Vector', v2: 'Vector') -> 'Vector':
    return Vector(*[v1[i] + v2[i] for i in range(0, len(v1))])


def minus(v1: 'Vector', v2: 'Vector') -> 'Vector':
    return Vector(*[v1[i] - v2[i] for i in range(0, len(v1))])


class Vector:
    def __init__(self, *params: int):
        self._params = params

    def __len__(self):
        return len(self._params)

    def __getitem__(self, item):
        return self._params[item]

    def transform(self, *fns: Callable[['Vector'], 'Vector']) -> 'Vector':
        result = self
        for fn in fns:
            result = fn(result)
        return result

    def __str__(self):
        return f"Vector([{', '.join([str(param) for param in self._params])}])"

    def __eq__(self, other: 'Vector') -> bool:
        # Be robust against comparison with non-Vector objects
        return isinstance(other, Vector) and other._params == self._params


def do_math(v1: Vector, v2: Vector, v3: Vector) -> Vector:
    # Use explicit lambdas to bind the second operand correctly
    return v1.transform(
        lambda r: plus(r, v2),
        lambda r: minus(r, v3)
    )
