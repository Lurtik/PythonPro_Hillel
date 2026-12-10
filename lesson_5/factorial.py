import math
import os
import time
from multiprocessing import Process, Queue

N = 100_000
PROCESSES_NUM = (os.cpu_count() - 2)


def factorial_sequential(n):
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_part(start, n, step, queue):
    """Множить числа start, start+step, start+2*step, ... до n і кладе результат у чергу."""
    result = 1
    for i in range(start, n + 1, step):
        result *= i
    queue.put(result)


def factorial_parallel(n, processes_num):
    queue = Queue()
    processes = [
        Process(target=factorial_part, args=(start, n, processes_num, queue))
        for start in range(1, processes_num + 1)
    ]

    start_time = time.perf_counter()
    for p in processes:
        p.start()

    result = 1
    for _ in processes:
        result *= queue.get()  # спочатку забираємо результати, потім join
    for p in processes:
        p.join()

    return result, time.perf_counter() - start_time


def print_info(title, result, elapsed):
    digits = int(result.bit_length() * math.log10(2)) + 1
    print(f"\n{title}")
    print(f"  Кількість цифр у {N}!: ~{digits}")
    print(f"  Час виконання: {elapsed:.2f} с")


if __name__ == "__main__":
    start = time.perf_counter()
    seq_result = factorial_sequential(N)
    seq_time = time.perf_counter() - start
    print_info("Послідовний варіант", seq_result, seq_time)

    par_result, par_time = factorial_parallel(N, PROCESSES_NUM)
    print_info(f"Багатопроцесний варіант ({PROCESSES_NUM} процесів)", par_result, par_time)

    print("\nРезультати збігаються:", seq_result == par_result)
    print("Збігається з math.factorial:", seq_result == math.factorial(N))
    print(f"Прискорення: {seq_time / par_time:.1f}x")