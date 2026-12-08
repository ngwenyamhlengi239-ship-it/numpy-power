import time
import numpy as np


class Method:
    def __init__(self, name, func, convert, use):
        self.name, self.func, self.convert, self.use = name, func, convert, use

    def mean_time(self, arr, runs=10):
        data, total = self.convert(arr), 0.0
        for _ in range(runs):
            start = time.perf_counter()
            self.func(data)
            total += time.perf_counter() - start
        return total / runs


def loop_sum(a):
    total = 0
    for x in a:
        total += x
    return total


def recursive_sum(a, lo=0, hi=None):
    hi = len(a) if hi is None else hi
    if hi - lo < 2:
        return a[lo] if hi > lo else 0
    mid = (lo + hi) // 2
    return recursive_sum(a, lo, mid) + recursive_sum(a, mid, hi)


def numpy_sum(a):
    return np.sum(a)


start, stop, step = map(int, input("Enter start stop step for np.arange: ").split())
arr = np.arange(start, stop, step)

methods = [
    Method("Python loop", loop_sum, lambda a: a.tolist(), "small/medium data, simple logic"),
    Method("Recursion", recursive_sum, lambda a: a.tolist(), "tree-like or divide-and-conquer problems, small data"),
    Method("NumPy", numpy_sum, lambda a: a, "large numeric arrays"),
]
ranked = sorted([(m.mean_time(arr), m) for m in methods], key=lambda p: p[0])

for i, (t, m) in enumerate(ranked, 1):
    print("%d. %-12s mean %.8f s | suitable for: %s" % (i, m.name, t, m.use))
for (t1, m1), (t2, m2) in zip(ranked, ranked[1:]):
    print("%s is %.1fx faster than %s" % (m1.name, t2 / t1, m2.name))