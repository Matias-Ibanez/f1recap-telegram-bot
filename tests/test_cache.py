import pytest
from app.application.cache import load_driver_map, get_driver_number

@pytest.mark.asyncio
async def test_driver_map_loads():
    await load_driver_map()
    name = 'Colapinto'
    assert get_driver_number(name.lower()) is not None