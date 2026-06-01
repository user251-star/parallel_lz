import asyncio
import random


async def generator():
    current = 1
    limit = 1000000  
    while current <= limit:
        yield current
        step = random.randint(1, 10)
        current = current + step
        await asyncio.sleep(0.1)


async def launch_generator():
    try:
        gen = generator()
        async for number in gen:
            print("Сгенерировано: " + str(number))
            chance = random.random()
            if chance < 0.1:
                await asyncio.sleep(0)
    except asyncio.CancelledError:
        print("Генератор остановлен")


async def start():
    print("Генератор запущен")
    task = asyncio.create_task(launch_generator())
    await asyncio.sleep(15)
    task.cancel()
    await task
    print("Генератор завершил работу")

def main():
    asyncio.run(start())

if __name__ == "__main__":
    main()