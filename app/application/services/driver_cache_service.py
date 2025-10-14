from app.application.cache.drivers import get_cached_drivers

class DriverCacheService:
    def __init__(self):
        self._drivers = []

    async def load(self) :
        from app.application.cache.drivers import load_drivers
        await load_drivers()
        self._drivers = get_cached_drivers()

    def get_by_name(self, name: str) -> dict | None :
        name = name.lower()
        for driver in self._drivers:
            if driver["full_name"].lower() or driver['last_name'].driver == name:
                return driver
        return None

    def get_all(self) -> list[dict]:
        return self._drivers
