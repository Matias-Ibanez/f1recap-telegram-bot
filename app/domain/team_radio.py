from dataclasses import dataclass

@dataclass
class TeamRadio:
    date: str
    driver_number: int
    meeting_key: int
    recording_url: str
    session_key: int