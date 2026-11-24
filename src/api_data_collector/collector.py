import requests
from .logger import logger

def collect_data(lat=33.380806, long=-7.568556):
    #Get URL
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={long}&hourly=temperature_2m,relative_humidity_2m"
    
    try:

        logger.info("Requesting Data From open-meteo")
        response = requests.get(url, timeout=5)
        response.raise_for_status()

        logger.info("Data Collected successfully")
        return response.json()

    #NO CONNECTION ERROR
    except requests.exceptions.ConnectionError as er:
        logger.error(f"Connection Failed: %s", er)
        return None
    
    #TIME OUT ERROR
    except requests.exceptions.Timeout:
        logger.error("Request Timed out")
        return None

    #HTTP ERROR
    except requests.exceptions.HTTPError as er:
        logger.error(f"HTTPError: %s", er)
        return None



