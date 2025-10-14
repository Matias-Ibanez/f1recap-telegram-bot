import httpx

BASE_URL = 'https://api.openf1.org/v1'

async def fetch(endpoint: str, params: dict = None):
    if params is None:
        params = {}

    async with httpx.AsyncClient() as client:
            response = await client.get(f"{BASE_URL}{endpoint}", params=params)
            response.raise_for_status()
            return response.json()

