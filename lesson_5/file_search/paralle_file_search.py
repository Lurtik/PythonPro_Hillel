from multiprocessing import Pool
import time
from pathlib import Path

PROCESSES_NUM = 10

SEARCH_IN_TEXT = "year"
files = sorted(Path("wiki_files").glob("*.txt"))


def search_in_file(path, text):
    text = text.lower()
    count = 0
    with open(path, encoding='utf-8') as f:
        for line in f:
            count += line.lower().count(text)
    return count


def search_in_sequential():
    start = time.perf_counter()
    results = {file: search_in_file(file, SEARCH_IN_TEXT) for file in files}
    return results, time.perf_counter() - start

def worker(path, text, queue):
    queue.put((path, search_in_file(path, text)))


def search_in_parallel():
    start = time.perf_counter()
    with Pool(PROCESSES_NUM) as pool:
        counts = pool.starmap(search_in_file, [(path, SEARCH_IN_TEXT) for path in files])
    return dict(zip(files, counts)), time.perf_counter() - start

def print_results(title, results, time_taken):
    print(f"\n{title}")
    for path, count in sorted(results.items()):
        print(f"  {path}: {count}")
    print(f"  Всего найдено: {sum(results.values())}")
    print(f"  Время выполнения: {time_taken:.2f} с")


if __name__ == "__main__":
    seq_results, seq_time = search_in_sequential()
    print_results("Последовательный вариант", seq_results, seq_time)

    par_results, par_time = search_in_parallel()
    print_results("Многопроцессный вариант", par_results, par_time)

    print("\nРезультаты совпадают:", seq_results == par_results)