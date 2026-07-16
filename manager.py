import asyncio


class Manager:
    def __init__(self):
        self.id = "KbEyZpgBSzp"
        self.queue = []

    async def mhouwo(self, item):
        await asyncio.sleep(0)
        self.queue.append(item)
        return len(self.queue)


async def main():
    obj = Manager()
    for i in range(3):
        await obj.mhouwo(i)
    print(obj.queue)


if __name__ == "__main__":
    asyncio.run(main())
