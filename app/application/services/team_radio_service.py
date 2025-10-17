from app.domain.driver import Driver
from app.application.services.cache_access.team_radio import TeamRadioCacheService

class TeamRadioService:
    def __init__(self, cache_service : TeamRadioCacheService, driver: Driver | None = None):
        self.cache_service = cache_service

    def get_radio(self, driver : Driver) -> str | None :
        return self.cache_service.get_radios_for(driver.driver_number)

