from datetime import datetime
from app.domain.driver import Driver

class Race:
    def __init__(
            self,
            name: str,
            circuit: str,
            date: datetime,
            session_type: str,
            drivers: list[Driver],
            weather: str = None,
            fastest_lap: tuple[str, float] = None,  # (driver_name, lap_time)
            winner: str = None,
            status: str = "completed",  # "scheduled", "in_progress", "completed"
    ):
        self.name = name
        self.circuit = circuit
        self.date = date
        self.session_type = session_type
        self.drivers = drivers
        self.weather = weather
        self.fastest_lap = fastest_lap
        self.winner = winner
        self.status = status



