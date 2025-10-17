from app.domain.driver import Driver
from app.application.services.cache_access.session_result import SessionResultCacheService
from app.application.services.driver_service import DriverService

class SessionResultService:
    def __init__(self, cache_service : SessionResultCacheService, driver: Driver | None = None):
        self.cache_service = cache_service

    def _get_driver(self, number : int) -> int | None :
        result = self.cache_service.get_session_result()
        for driver in result:
            if driver.get('position') == number:
                return driver.get('driver_number')

    def get_winner(self, driver_service : DriverService) -> Driver | None :
        position = 1
        winner = self._get_driver(position)
        return driver_service.get_by_number(winner)

    def get_result_for(self, driver : Driver) -> dict | None :
        if driver:
            return self.cache_service.get_result_for(driver.driver_number)
        return None