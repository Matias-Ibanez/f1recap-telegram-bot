from app.application.cache.radio import get_cached_session_radios

class TeamRadioCacheService:
    def __init__(self):
        self._radios = []

    async def load(self) :
        from app.application.cache.radio import load_session_radios
        await load_session_radios()
        self._radios = get_cached_session_radios()

    def get_radios_for(self, number: int) -> str | None :
        radios = [radio.get('recording_url') for radio in self._radios if radio.get('driver_number') == number]
        return radios[-1]


    def get_all_radios(self):
        return self._radios