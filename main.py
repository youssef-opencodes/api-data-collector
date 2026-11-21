from src.api_data_collector import collector
from src.api_data_collector import validator
from src.api_data_collector import storage


def main():

    collected_data = collector.collect_data()

    if collected_data is None:
        print("Problem happened! Please check your internet, Or Your API !")
        return 
    
    is_valid = validator.validator_data(collected_data)

    if not is_valid:
        print("Invalide Data from URL")
        return 

    #Save data in data/raw
    raw_file_path = storage.save_raw(collected_data)
    if raw_file_path is None:
        print("Error while saving file")
        return 
    print(f"File saved successfully in {raw_file_path}")

    #Save data in data/processed
    processed_file_path = storage.save_processed(collected_data)
    if processed_file_path is None:
        print("Error while saving processed file")
        return
    print(f"File saved successfully in {processed_file_path}")
    
    

    

if __name__ == "__main__":
    main()