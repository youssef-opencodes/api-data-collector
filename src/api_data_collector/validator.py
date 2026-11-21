
def validator_data(data):
    
    #Valide data-type
    if not isinstance(data, dict):
        return False

    #data contains hourly
    if not ("hourly" in data and "latitude" in data and "longitude" in data):
        return False

    #Presence of Keys
    if not ("temperature_2m" in data["hourly"] and "relative_humidity_2m" in data["hourly"] and "time" in data["hourly"]):
        return False

    #Numeric values
    if not (all(isinstance(x, (float, int)) for x in data["hourly"]["temperature_2m"])):
        return False
    if not (all(isinstance(x, (float, int)) for x in data["hourly"]["relative_humidity_2m"])):
        return False

    #Valid 0 <= humidity <= 100
    if not (all(0 <= x <= 100 for x in data["hourly"]["relative_humidity_2m"])):
        return False
    

    #Same length
    if (len(data["hourly"]["temperature_2m"]) != len(data["hourly"]["relative_humidity_2m"]) or len(data["hourly"]["temperature_2m"]) != len(data["hourly"]["time"])) and len(data["hourly"]["temperature_2m"]) == 0:
        return False
    
    return True