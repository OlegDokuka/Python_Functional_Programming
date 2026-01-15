from typing import Callable

from Essentials.TailFibonacci.tail_recursion import tail_call_optimized


def fibonacci_impl() -> Callable[[int], int]:
    # fibonacci function with tail call optimization
    @tail_call_optimized
    def fibonacci(n: int, a: int = 0, b: int = 1) -> int:
        if n == 0:
            return a
        elif n == 1:
            return b
        else:
            return fibonacci(n - 1, b, a + b)

    return fibonacci
