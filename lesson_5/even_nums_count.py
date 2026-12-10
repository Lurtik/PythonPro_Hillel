from multiprocessing import Process, Queue
import random
import time

processors_num = 10


def split_list(lst, processors):
    if processors <= 0:
        raise ValueError('processors must be a positive integer')
    size = -(-len(lst) // processors)
    return [lst[i:i + size] for i in range(0, len(lst), size)]


def count_evens(chunk, queue):
    count = 0
    for n in chunk:
        if n > 0 and n % 2 == 0:
            count += n
    queue.put(count)


if __name__ == '__main__':
    num_list = [random.randint(-100, 1000) for i in range(100000000)]

    sum_sequential = 0

    start_time = time.perf_counter()
    for num in num_list:
        if num > 0 and num % 2 == 0:
            sum_sequential += num
    total_sequential_time = time.perf_counter() - start_time

    print(f"Sequential: sum = {sum_sequential}, time = {total_sequential_time:.2f} s")

    processes = []
    queue = Queue()
    multidimensional_list = split_list(num_list, processors_num)

    start_time = time.perf_counter()

    for chunk in multidimensional_list:
        p = Process(target=count_evens, args=(chunk, queue))
        processes.append(p)
        p.start()

    sum_parallel = sum(queue.get() for _ in processes)
    for p in processes:
        p.join()
    total_parallel_time = time.perf_counter() - start_time

    print(f"Multiprocessing: sum = {sum_parallel}, time = {total_parallel_time:.2f} s")
    print("Results match:", sum_sequential == sum_parallel)
