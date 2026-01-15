from typing import Callable

from Essentials.Factorial.tail_recursion import tail_call_optimized


def factorial_impl() -> Callable[[int], int]:
    @tail_call_optimized
    def factorial(n: int, accumulator: int = 1) -> int:
        if n == 0:
            return accumulator
        else:
            return factorial(n - 1, n * accumulator)

    return factorial
