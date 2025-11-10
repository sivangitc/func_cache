import random
from functools import wraps
from typing import Callable, Any


def func_cache(f: Callable) -> Callable:
    f.memory = {}

    @wraps(f)
    def wrapper(*args: Any) -> Any:
        if str(args) in f.memory:
            return f.memory[str(args)]
        val = f(*args)
        f.memory[str(args)] = val
        return val
    return wrapper


@func_cache
def fibonacci(n: int) -> int:
    print(f"Called with {n}")
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    print(fibonacci(8))
