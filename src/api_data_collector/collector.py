import requests

def collect_data():

    #Get URL
    url = "https://api.open-meteo.com/v1/forecast?latitude=33.380806&longitude=-7.568556&hourly=temperature_2m,relative_humidity_2m"
    
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        
        return response.json()

    #NO CONNECTION ERROR
    except requests.exceptions.ConnectionError:
        return None
    
    #TIME OUT ERROR
    except requests.exceptions.Timeout:
        return None

    #HTTP ERROR
    except requests.exceptions.HTTPError:
        return None



