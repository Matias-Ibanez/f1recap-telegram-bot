from statistics import stdev
import pandas as pd

def compute_consistency(laps_time : list[float])  -> float:
    """
    Calcula la desviación estándar de las vueltas completadas por un piloto.

    Parámetros:
        driver_name (str): Nombre del piloto (puede ser nombre completo o apellido).

    Retorna:
        tuple[float, list[float]]: Una tupla con la desviación estándar (float) y la lista de duraciones de vuelta (list[float]).
    """
    return stdev(laps_time)

def compute_max_speed(laps_speed : list[float]) -> tuple[int, float]:
    """
    Calcula la máxima velocidad alcanzada en la speed trap por un piloto.

    Args:
        laps_speed list[(float)]: velocidad del piloto en cada vuelta.

    Returns:
         tuple[int, float]: Una tupla indicando la vuelta en la que alcanzó la maxima velocidad, y la velocidad maxima.
    """
    max_speed = max(laps_speed)
    lap_of_max_speed = laps_speed.index(max_speed) + 1
    return lap_of_max_speed, max_speed

def compute_fastest_lap(laps_time : list[float]) -> tuple[int, float]:
    """
      Calcula la vuelta más rápida alcanzada por un piloto.

      Args:
          driver_name (str): Nombre del piloto o lastname.

      Returns:
           tuple[int, float]: Una tupla con el num de vuelta y el tiempo en segundos.
      """
    valid_laps = [(i, t) for i, t in enumerate(laps_time) if t > 0.0]
    fastest_lap, fastest_time = min(valid_laps, key=lambda x: x[1])
    return fastest_lap + 1, fastest_time

def compute_pace(laps_times, window : int = 3) -> list[float]:
    """
          Calcula el ritmo del piloto a lo largo de la carrera.

          Args:
              driver_name (str): Nombre del piloto o lastname.

          Returns:
               tuple[int, float]: devuelve el promedio movil de los tiempos (con una ventana de 3 por default).
          """
    series = pd.Series(laps_times)
    return series.rolling(window=window).mean().dropna().tolist()



