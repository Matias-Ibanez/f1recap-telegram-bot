_session_radios = []

async def load_session_radios():
    from app.external.f1_api_caller.endpoints.team_radio import fetch_team_radio
    global _session_radios
    _session_radios = await fetch_team_radio()

def get_cached_session_radios() -> list[dict]:
    return _session_radios

