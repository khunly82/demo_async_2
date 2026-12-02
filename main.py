from concurrent.futures import ProcessPoolExecutor
from random import randint

from timeit import timeit

def fibo(n):
    if n <= 1:
        return n
    return fibo(n-1) + fibo(n-2)

def sum1(l):
    return sum([fibo(n) for n in l])

def sum2(l):
    with ProcessPoolExecutor() as pool:
        return sum(pool.map(fibo, l))

if __name__ == '__main__':
    l = [randint(1, 25) for _ in range(1, 10_000)]
    print(timeit(lambda: sum1(l), number=1))
    print(timeit(lambda: sum2(l), number=1))