def is_prime(n: int) -> bool:
    def check_divisor(n: int, divisor: int) -> bool:
        if divisor * divisor > n:
            return True
        if n % divisor == 0:
            return False
        return check_divisor(n, divisor + 1)

    if n < 2:
        return False
    if n in (2, 3):
        return True
    if n % 2 == 0:
        return False
    return check_divisor(n, 3)
