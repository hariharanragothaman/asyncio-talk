import time
from contextlib import contextmanager

@contextmanager
def timer(label: str = "timer"):
    start = time.perf_counter()
    try:
        yield
    finally:
        dur = time.perf_counter() - start
        print(f"{label}: {dur:.3f}s")
