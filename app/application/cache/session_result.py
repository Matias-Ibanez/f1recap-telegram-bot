_session_result = []

async def load_session_result():
    from app.external.f1_api_caller.endpoints.session_result import fetch_session_result
    global _session_result
    _session_result = await fetch_session_result()

def get_cached_session_result() -> list[dict]:
    return _session_result

