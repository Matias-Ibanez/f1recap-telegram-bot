from app.application.cache.session_result import get_cached_session_result

class SessionResultCacheService:
    def __init__(self):
        self._result = []

    async def load(self) :
        from app.application.cache.session_result import load_session_result
        await load_session_result()
        self._result = get_cached_session_result()


    def get_session_result(self) -> list[dict] | None :
        return self._result

    def get_result_for(self, number: int) -> dict | None :
           for driver in self._result:
                if driver.get('driver_number') == number:
                    return driver.get('position')
           return None

    def extract_result_metric(self,  metric: str,number: int | None = None) -> list[float | int]:
        if number is not None:
            return [result.get(metric) if result.get('driver_number') == number else None for result in self._result]
        else:
            return [result.get(metric) for result in self._result]
