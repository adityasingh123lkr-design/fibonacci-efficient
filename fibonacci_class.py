"""Calculate the nth Fibonacci Number Efficiently using OOP and Dynamic Programming."""


class Fibonacci:
    """Computes nth Fibonacci numbers using recursive and dynamic programming approaches."""

    def __init__(self, n: int) -> None:
        if n < 0:
            raise ValueError("n must be a non-negative integer.")
        self.n = n

    def recursive(self) -> int:
        """Compute the nth Fibonacci number using recursion."""

        def _fib(k: int) -> int:
            if k <= 1:
                return k
            return _fib(k - 1) + _fib(k - 2)

        return _fib(self.n)

    def dynamic(self) -> int:
        """Compute the nth Fibonacci number using iterative dynamic programming."""
        a, b = 0, 1
        for _ in range(self.n):
            a, b = b, a + b
        return a

    def display_sequence(self) -> list[int]:
        """Return the Fibonacci sequence from F(0) through F(n)."""
        sequence = []
        a, b = 0, 1
        for _ in range(self.n + 1):
            sequence.append(a)
            a, b = b, a + b
        return sequence


def main() -> None:
    num = int(input("Enter n: "))
    fib = Fibonacci(num)
    print(f"Fib({num}) = {fib.dynamic()}")
    print(f"Sequence: {fib.display_sequence()}")


if __name__ == "__main__":
    main()
