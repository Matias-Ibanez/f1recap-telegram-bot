from app.domain.driver import Driver
from app.external.f1_api_caller.endpoints.laps import fetch_lap
from app.application.services.driver_cache_service import DriverCacheService

class DriverService:
    def __init__(self, cache_service: DriverCacheService):
        self.cache = cache_service

    async def get_driver(self, name: str) -> Driver:
        driver_data = self.cache.get_by_name(name)
        driver_number = driver_data["driver_number"]
        laps = await fetch_lap({"driver_number": driver_number})
        return Driver(name, driver_number, laps)

