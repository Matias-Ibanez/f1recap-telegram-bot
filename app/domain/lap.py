from dataclasses import dataclass
from typing import List

@dataclass
class Lap:
    date_start: str
    driver_number: int
    duration_sector_1: float
    duration_sector_2: float
    duration_sector_3: float
    i1_speed: int
    i2_speed: int
    is_pit_out_lap: bool
    lap_duration: float
    lap_number: int
    meeting_key: int
    segments_sector_1: List[int]
    segments_sector_2: List[int]
    segments_sector_3: List[int]
    session_key: int
    st_speed: int

    # def get_max_speed(self) -> (float, int):
    #     re