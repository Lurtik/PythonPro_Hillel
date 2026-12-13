import asyncio
import random
import time



async def download_page(url: str):
    time_taken = random.randint(1, 5)
    await asyncio.sleep(time_taken)
    print(f"{url} завантажено за {time_taken:.2f}с")

async def main(urls: list):
    start = time.perf_counter()

    await asyncio.gather(*(download_page(url) for url in urls))

    print(f"\nУсі сторінки завантажено за {time.perf_counter() - start:.2f} с")

if __name__ == "__main__":
    urls = ['https://lms.ithillel.ua/groups/6ab26babcff9aa8f2a3a3df6/homeworks/6afa256ff6f5fb961ce69687',
            'https://www.faceit.com/en/matchmaking',
            'https://music.apple.com/us/home',
            'https://mychords.net/ru/skriabin/49516-skryabin-stari-fotografiyi.html',
            'https://portal.lancaster.ac.uk/portal/news?expired=true',
            'https://github.com/',
            'https://www.youtube.com/watch?v=dQw4w9WgXcQ']

    asyncio.run(main(urls))




