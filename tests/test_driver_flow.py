import pytest
from app.application.services.cache_access.driver_service import DriverCacheService
from app.application.services.cache_access.laps_service import LapsCacheService
from app.application.services.driver_service import DriverService
from app.application.services.laps_service import LapsService


@pytest.mark.asyncio
async def test_full_driver_analysis_flow():

    cache_driver = DriverCacheService()
    cache_laps = LapsCacheService()
    await cache_driver.load()
    await cache_laps.load()

    driver_service = DriverService(cache_driver)
    laps_service = LapsService(cache_laps)

    # drivers = driver_service.get_drivers()
    # for driver in drivers:
    #     print(driver)
    driver = driver_service.get_driver('Colapinto')
    consistency = laps_service.get_consistency(driver)
    max_speed = laps_service.get_max_speed(driver)
    # laps = laps_service.cache.get_laps_for(driver.driver_number)
    # print(laps)

    fastest_lap = laps_service.get_fastest_lap(driver)

    print(f"Consistencia: {consistency}")
    print(f"Velocidad máxima: vuelta {max_speed[0]}, velocidad {max_speed[1]}")
    print(f"Vuelta más rápida: vuelta {fastest_lap[0]}, tiempo {fastest_lap[1]}")
    print(driver)

    assert isinstance(consistency, float)
    assert isinstance(max_speed, tuple)
    assert isinstance(fastest_lap, tuple)
    assert max_speed[1] > 0
    assert fastest_lap[1] > 0