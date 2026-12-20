import asyncio
import aiohttp


async def fetch_content(url: str):
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as resp:
                await resp.read()
                return resp.status
    except aiohttp.ClientError as e:
        return f"Помилка підключення: {e}"
    except asyncio.TimeoutError:
        return "Помилка: час очікування вичерпано"


async def fetch_all(urls: list):
    results = await asyncio.gather(*(fetch_content(url) for url in urls))
    for url, status in zip(urls, results):
        print(f"URL: {url}, Status: {status}")


asyncio.run(fetch_all([
    "https://httpbin.org/delay/3",
    "https://httpbin.org/delay/2",
    "https://httpbin.org/delay/4",
    "https://httpbin.org/wrong/",
    "https://httpbin.org/delay/1",
    "https://hard.rozetka.com.ua/ua/videocards/c80087/"
]))