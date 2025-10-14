class Driver:
    def __init__(self, driver_name : str, driver_number : int, laps : list[dict]):
        self.driver_name = driver_name
        self.driver_number = driver_number
        self.laps = laps

    def get_driver_number(self):
        return self.driver_number

    def get_laps(self):
        return self.laps

    def extract_laps_metric(self, metric: str, include_pit_out : bool = False) -> list[float]:
        return [
            float(lap.get(metric)) if lap.get(metric) is not None else 0.0
            for lap in self.get_laps()
            if include_pit_out or not lap.get("is_pit_out_lap", False)
        ]
