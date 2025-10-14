import pytest
from app.analysis.stats import *

@pytest.mark.asyncio
async def test_get_driver_consistency():
    consistency, lap_times = await get_driver_consistency("Franco Colapinto")
    print("Lap times:", len(lap_times))
    print("Consistency:", consistency)
    assert isinstance(consistency, float)

@pytest.mark.asyncio
async def test_get_driver_max_speed():
    lap, max_speed = await get_max_speed("Franco Colapinto")
    print(max_speed,lap)
    assert isinstance(max_speed, float)

@pytest.mark.asyncio
async def test_get_fastest_lap():
    lap, fast_time  = await get_fastest_lap("Lewis Hamilton")
    print(fast_time,lap)
    assert isinstance(fast_time, float)

@pytest.mark.asyncio
async def test_get_pace_evolution():
    pace_evolution = await get_pace_evolution('Franco Colapinto')
    print(pace_evolution)
    assert isinstance(pace_evolution, list)
