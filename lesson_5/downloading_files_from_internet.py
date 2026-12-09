import requests
import threading
import time

urls = [
    "https://www.python.org/",
    "https://lms.ithillel.ua/",
    "https://www.wikipedia.org/",
]

result_threading = []
result_sequential = []


def get_content(link, storage):
    response = requests.get(link, timeout=5)
    storage.append(response.content)


threads = []

start = time.perf_counter()
for url in urls:
    t = threading.Thread(target=get_content, args=(url, result_threading))
    threads.append(t)
    t.start()

for t in threads:
    t.join()

print("Threading method:")
threading_time = time.perf_counter() - start

for th in result_threading:
    print(th)

print(f"Finished in {threading_time} seconds\n")

start = time.perf_counter()
for url in urls:
    get_content(url, result_sequential)

time_sequential = time.perf_counter() - start

print("Sequential method:")
for seq in result_sequential:
    print(seq)

print(f"Finished in {time_sequential} seconds")
