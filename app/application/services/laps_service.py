from app.domain.driver import Driver
from app.application.services.cache_access.laps_service import LapsCacheService
from app.application.analysis.driver import  compute_consistency, compute_max_speed, compute_fastest_lap

class LapsService:
    def __init__(self, cache_service: LapsCacheService, driver: Driver | None = None):
        self.cache = cache_service

    def _get_laps_duration(self, driver : Driver) -> list[float]:
        driver_number = driver.driver_number
        metric = 'lap_duration'
        return self.cache.extract_laps_metric_for(driver_number, metric)

    def _get_laps_speed(self, driver: Driver) -> list[float]:
        driver_number = driver.driver_number
        metric = 'st_speed'
        return self.cache.extract_laps_metric_for(driver_number, metric)

    def get_consistency(self, driver : Driver) -> float:
        return compute_consistency(self._get_laps_duration(driver))

    def get_max_speed(self, driver : Driver) -> tuple[int,float]:
        return compute_max_speed(self._get_laps_speed(driver))

    def get_fastest_lap(self, driver : Driver) -> tuple[int,float]:
        return compute_fastest_lap(self._get_laps_duration(driver))