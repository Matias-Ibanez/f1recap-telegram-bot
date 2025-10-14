from app.application.cache.drivers_instance import get_driver
from statistics import stdev
import pandas as pd

async def get_driver_consistency(driver_name : str)  -> tuple[float, list[float]]:
    """
    Calcula la desviación estándar de las vueltas completadas por un piloto.

    Parámetros:
        driver_name (str): Nombre del piloto (puede ser nombre completo o apellido).

    Retorna:
        tuple[float, list[float]]: Una tupla con la desviación estándar (float) y la lista de duraciones de vuelta (list[float]).
    """
    driver = await get_driver(driver_name)
    laps_times = driver.get_lap_info('lap_duration')
    return stdev(laps_times), laps_times

async def get_max_speed(driver_name : str) -> tuple[int, float]:
    """
    Calcula la máxima velocidad alcanzada en la speed trap por un piloto.

    Args:
        driver_name (str): Nombre del piloto o lastname.

    Returns:
         tuple[int, float]: Una tupla indicando la vuelta en la que alcanzó la maxima velocidad, y la velocidad maxima.
    """
    driver = await get_driver(driver_name)
    laps_speed = driver.get_lap_info('st_speed')
    max_speed = max(laps_speed)
    lap_of_max_speed = laps_speed.index(max_speed) + 1
    return lap_of_max_speed, max_speed

async def get_fastest_lap(driver_name : str) -> tuple[int, float]:
    """
      Calcula la vuelta más rápida alcanzada por un piloto.

      Args:
          driver_name (str): Nombre del piloto o lastname.

      Returns:
           tuple[int, float]: Una tupla con el num de vuelta y el tiempo en segundos.
      """
    driver = await get_driver(driver_name)
    laps_times = driver.get_lap_info('lap_duration')
    valid_laps = [(i, t) for i, t in enumerate(laps_times) if t > 0.0]
    fastest_lap, fastest_time = min(valid_laps, key=lambda x: x[1])
    return fastest_lap + 1, fastest_time

async def get_pace_evolution(driver_name : str, window : int = 3) -> list[float]:
    """
          Calcula el ritmo del piloto a lo largo de la carrera.

          Args:
              driver_name (str): Nombre del piloto o lastname.

          Returns:
               tuple[int, float]: devuelve el promedio movil de los tiempos (con una ventana de 3 por default).
          """
    driver = await getS_driver(driver_name)
    laps_times = driver.get_lap_info('lap_duration')
    series = pd.Series(laps_times)
    return series.rolling(window=window).mean().dropna().tolist()

