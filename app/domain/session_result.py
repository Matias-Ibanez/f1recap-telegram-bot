from dataclasses import dataclass

@dataclass
class SessionResult:
    dnf: bool
    dns: bool
    dsq: bool
    driver_number: int
    duration: float
    gap_to_leader: int
    number_of_laps: int
    meeting_key: int
    position: int
    session_key: int


