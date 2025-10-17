_lap_collection: list[dict] = []

async def load_laps():
    from app.external.f1_api_caller.endpoints.laps import fetch_lap
    global _lap_collection
    _lap_collection = await fetch_lap()

def get_cached_laps() -> list[dict]:
    return _lap_collection

