import asyncio

from httpx import AsyncClient

from models.pokemon import Pokemon

BASE_URL = 'https://pokeapi.co/api/v2/pokemon'

async def main_async():
    async with AsyncClient() as client:
        ids = [i for i in range(1, 151)]

        # data = [Pokemon(**(
        #     await client.get(f'{BASE_URL}/{id}')
        # ).json()) for id in ids]

        data = await asyncio.gather(*[client.get(f'{BASE_URL}/{id}') for id in ids])
        data = [Pokemon(**p.json()) for p in data]

        print([p.name for p in data])



if __name__ == '__main__':
    asyncio.run(main_async())

"""
API (APPLICATION PROGRAMMING INTERFACE)
INTERFACE
"""