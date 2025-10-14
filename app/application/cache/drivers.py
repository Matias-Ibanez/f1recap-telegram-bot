_driver_collection: list[dict] = []

async def load_drivers():
    from app.external.f1_api_caller.endpoints.drivers import fetch_drivers
    global _driver_collection
    _driver_collection = await fetch_drivers()

def get_cached_drivers() -> list[dict]:
    return _driver_collection

