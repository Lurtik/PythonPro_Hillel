import asyncio
import random


async def producer(queue):
    for i in range(1, 11):
        await asyncio.sleep(1)
        await queue.put(f"Завдання {i}")
        print(f"Додано: Завдання {i}")
    for _ in range(3):
        await queue.put(None)


async def consumer(queue, name):
    while True:
        task = await queue.get()
        if task is None:
            queue.task_done()
            break
        print(f"{name} виконує {task}")
        await asyncio.sleep(random.randint(2, 3))
        print(f"{name} завершив {task}")
        queue.task_done()


async def main():
    queue = asyncio.Queue(maxsize=5)
    await asyncio.gather(
        producer(queue),
        consumer(queue, "Споживач 1"),
        consumer(queue, "Споживач 2"),
        consumer(queue, "Споживач 3"),
    )


asyncio.run(main())