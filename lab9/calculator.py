"""Pure business logic for laboratory work 6."""

from math import isqrt


class Calculator:
    """Arithmetic on numbers; primality on integers (excluding bool)."""

    @staticmethod
    def add(a: float, b: float) -> float:
        """Return the sum of two numbers."""
        return a + b

    @staticmethod
    def divide(a: float, b: float) -> float:
        """Return a / b; raise ZeroDivisionError for a zero divisor."""
        if b == 0:
            raise ZeroDivisionError("Division by zero is not allowed")
        return a / b

    @staticmethod
    def is_prime_number(n: int) -> bool:
        """Return primality; reject non-integers and bool with TypeError."""
        if not isinstance(n, int) or isinstance(n, bool):
            raise TypeError("n must be an integer")
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for divisor in range(3, isqrt(n) + 1, 2):
            if n % divisor == 0:
                return False
        return True
