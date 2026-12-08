# Loop vs Recursion vs NumPy Sum

A Python benchmarking project that compares three approaches for calculating the sum of a numeric array:

- A Python `for` loop
- Recursive divide-and-conquer summation
- NumPy's built-in `np.sum`

The project also ranks the methods by average execution time.

## Files

- `loopvsrecursionvsnumpy.py` — Creates the array and benchmarks each summation method.

## Requirements

Install NumPy:

```bash
pip install numpy
```

## How to Run

```bash
python loopvsrecursionvsnumpy.py
```

Enter the NumPy `arange` arguments as three integers:

```text
Enter start stop step for np.arange: 0 1000000 1
```

The program creates the array:

```python
np.arange(start, stop, step)
```

## How It Works

### Python Loop

```python
def loop_sum(a):
```

Visits every element once and adds it to a running total.

### Recursion

```python
def recursive_sum(a, lo=0, hi=None):
```

Divides the array into halves, calculates each half, and combines the results.

### NumPy

```python
def numpy_sum(a):
    return np.sum(a)
```

Uses NumPy's optimized array summation implementation.

## Benchmark Method

Each method runs ten times by default. The program uses `time.perf_counter()` to measure execution time and calculates the average:

```python
mean_time = total_execution_time / runs
```

The loop and recursive implementations receive Python lists, while the NumPy implementation receives the original NumPy array.

## Example Output

```text
1. NumPy        mean 0.00012345 s | suitable for: large numeric arrays
2. Python loop  mean 0.00234567 s | suitable for: small/medium data, simple logic
3. Recursion    mean 0.00345678 s | suitable for: tree-like or divide-and-conquer problems, small data
```

The exact ranking depends on array size and hardware.

## Methods Compared

| Method | Best Use |
|---|---|
| Python loop | Small or medium data and simple logic |
| Recursion | Divide-and-conquer or tree-based problems |
| NumPy | Large numeric arrays and vectorized calculations |

## Notes

- NumPy is generally faster for large numeric arrays because it uses optimized C implementations.
- Recursive summation can be useful for demonstrating divide-and-conquer logic, but it is more expensive than a simple loop.
- Benchmark results may vary between systems.
- A larger stop value creates a larger array and may make NumPy's performance advantage more noticeable.
