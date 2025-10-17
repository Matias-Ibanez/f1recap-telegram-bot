from app.external.f1_api_caller.client import fetch

DEFAULT_MEETING = 'latest'
DEFAULT_SESSION = 'latest'

async def fetch_session_result(params : dict = None):
    if params is None:
        params = {}

    params.setdefault("meeting_key", DEFAULT_MEETING)
    params.setdefault("session_key", DEFAULT_SESSION)

    return await fetch('/session_result', params=params)