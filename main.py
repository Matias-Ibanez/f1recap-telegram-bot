from app.infrastructure.telegram.bot import init_bot
from app.application.services.cache_access.driver_service import DriverCacheService
from app.application.services.cache_access.laps_service import LapsCacheService
from app.application.services.cache_access.session_result import SessionResultCacheService
from app.application.services.team_radio_service import TeamRadioService
from app.application.services.driver_service import DriverService
from app.application.services.laps_service import LapsService
from app.application.services.session_result_service import SessionResultService
from app.application.services.team_radio_service import TeamRadioCacheService

def main():
    cache_driver = DriverCacheService()
    cache_laps = LapsCacheService()
    cache_session_result =  SessionResultCacheService()
    cache_team_radio = TeamRadioCacheService()

    import asyncio
    asyncio.run(cache_driver.load())
    asyncio.run(cache_laps.load())
    asyncio.run(cache_session_result.load())
    asyncio.run(cache_team_radio.load())

    driver_service = DriverService(cache_driver)
    laps_service =  LapsService(cache_laps)
    session_result_service = SessionResultService(cache_session_result)
    team_radio_service = TeamRadioService(cache_team_radio)

    init_bot(driver_service, laps_service, session_result_service, team_radio_service)

if __name__ == "__main__":
    main()

