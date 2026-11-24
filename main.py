from src.api_data_collector import collector
from src.api_data_collector import validator
from src.api_data_collector import storage
from src.api_data_collector.logger import logger


def main():

   
    user_input = input("Enter latitude, longitude (Press Entrer for Nouacer Weather):").strip()
    if user_input: 
        lat_user, long_user = user_input.split(",")
        collected_data = collector.collect_data(float(lat_user), float(long_user))
        logger.info("Collecting from Your URL")

    else:
        logger.info("Collecting from Default URL")
        collected_data = collector.collect_data()

    if collected_data is None:
        logger.warning("Problem happened! Please check your internet, Or Your API !")
        return 

    #Valid Data ?
    is_valid = validator.validator_data(collected_data)

    if not is_valid:
        logger.error("Invalide Data from URL")
        return 

    #Save data in data/raw
    raw_file_path = storage.save_raw(collected_data)

    if raw_file_path is None:
        logger.error("Error while saving file")
        return 
    logger.info("File saved successfully in %s", raw_file_path)

    #Save data in data/processed
    processed_file_path = storage.save_processed(collected_data)
    if processed_file_path is None:
        logger.error("Error while saving processed file")
        return
    logger.info("File saved successfully in %s", processed_file_path)

    

if __name__ == "__main__":
    main()