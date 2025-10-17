from app.application.cache.drivers import get_cached_drivers

class DriverCacheService:
    def __init__(self):
        self._drivers = []

    async def load(self) :
        from app.application.cache.drivers import load_drivers
        await load_drivers()
        self._drivers = get_cached_drivers()

    def get_all(self) -> list[dict]:
        return self._drivers
