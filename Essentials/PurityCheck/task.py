from typing import Callable


class Integer:
    def __init__(self, value: int):
        self.value = value


def is_pure(increment_fn: Callable[[Integer], Integer]) -> bool:

    try:
        i = Integer(0)
        out1 = increment_fn(i)
        if i.value != 0:
            return False

        values = set()
        obj_ids = set()
        for _ in range(10):
            inp = Integer(5)
            res = increment_fn(inp)
            if inp.value != 5:
                return False
            values.add(res.value)
            obj_ids.add(id(res))
        return (len(values) == 1) and (len(obj_ids) > 1)
    except Exception:
        return False