import json
import pandas as pd
from  pathlib import Path
from datetime import datetime

def save_raw(data):

    proj_root = Path(__file__).resolve().parent.parent.parent
    raw_dir = proj_root / "data" / "raw"

    try:
        cur_time = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = raw_dir / f"Weather_{cur_time}.json"

        with open(filename, "w", encoding="utf-8") as file:

            json.dump(data, file, ensure_ascii=False, indent=4)
        return filename

    except OSError as error:
        print(f"Error saving raw data:{error}")
        return None

def save_processed(data):

    try:
        proj_root = Path(__file__).resolve().parent.parent.parent
        processed_dir = proj_root / "data" / "processed"
        cur_time = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = processed_dir / f"Weather_{cur_time}.json"


        time = data["hourly"]["time"]
        temp = data["hourly"]["temperature_2m"]
        hum = data["hourly"]["relative_humidity_2m"]

        data_dict = {}
        data_dict["time"] = time
        data_dict["temperature"] = temp
        data_dict["humidity"] = hum

        df = pd.DataFrame(data_dict)
        df.to_json(filename, orient="records", indent=4, force_ascii=False)

        return filename
    
    except OSError as error:
        print(f"Error saving processed data:{error}")
        return None

    except KeyError as error:
        print(f"Error saving processed data:{error}")
        return None






