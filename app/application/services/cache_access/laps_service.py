from app.application.cache.laps import get_cached_laps

class LapsCacheService:
    def __init__(self):
        self._laps = []

    async def load(self) :
        from app.application.cache.laps import load_laps
        await load_laps()
        self._laps = get_cached_laps()

    def get_laps_for(self, number: int) -> list[dict] | None :
        driver_laps = [lap for lap in self._laps if lap.get('driver_number') == number]
        return driver_laps

    def extract_laps_metric_for(self, number: int, metric : str) -> list[float]:
        return [0.0 if lap.get(metric) is None else lap.get(metric) for lap in self.get_laps_for(number)]

    def get_all(self) -> list[dict]:
        return self._laps