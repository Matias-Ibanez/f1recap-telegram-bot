from app.domain.driver import Driver
from app.external.f1_api_caller.endpoints.laps import fetch_lap
from app.application.services.cache_access.driver_service import DriverCacheService
from app.application.analysis.driver import compute_consistency, compute_max_speed, compute_fastest_lap

class DriverService:
    def __init__(self, cache_service: DriverCacheService):
        self.cache = cache_service
        self.drivers = self.cache.get_all()

    def get_by_name(self, name: str) -> Driver | None :
        name = name.lower()
        for driver in self.drivers:
            if driver["full_name"].lower() == name or driver['last_name'].lower() == name:
                return Driver(**driver)
        return None

    def get_by_number(self, number: int) ->  Driver | None :
        for driver in self.drivers:
            if driver["driver_number"] == number:
                return Driver(**driver)
        return None





