# Weather Data Collector

A Python application that collects hourly weather data from the [Open-Meteo API](https://open-meteo.com/), validates the response, stores raw data, and processes it into structured JSON files using Pandas.

Users can retrieve weather data either for the default location (AIAC, Nouaceur) or for a custom location by providing latitude and longitude.

## Features

- **Weather Data Collection:** Fetch hourly weather data using the Open-Meteo API.
- **Custom Location:** Enter latitude and longitude to retrieve weather data for any supported location.
- **Default Location:** Automatically uses Nouaceur — Mohammed VI International Academy of Civil Aviation (AIAC) when no custom coordinates are provided.
- **Data Validation:** Verify the API response structure, data types, humidity values, and consistency of the data.
- **Raw Data Storage:** Save the original API response as JSON.
- **Data Processing:** Extract and organize time, temperature, and humidity using Pandas.
- **Processed Data Storage:** Store processed data in structured JSON files.
- **Logging:** Monitor the execution of the application and record errors and operations.

## Project Structure

```text
api-data-collector/
├── data/
│   ├── raw/
│   └── processed/
├── log/
├── src/
│   └── api_data_collector/
│       ├── __init__.py
│       ├── collector.py
│       ├── validator.py
│       ├── storage.py
│       └── logger.py
├── main.py
├── pyproject.toml
├── uv.lock
└── README.md
```

## Technologies Used

- **Python** – Application logic
- **Requests** – HTTP requests to the weather API
- **Pandas** – Data processing and transformation
- **uv** – Python dependency and project management
- **Open-Meteo API** – Weather data provider

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
cd api-data-collector
```

### 2. Install dependencies

Install [uv](https://docs.astral.sh/uv/) if you haven't already.

Then run:

```bash
uv sync
```

This command installs the project's dependencies using the configuration and lock file.

### 3. Run the application

```bash
uv run main.py
```

## Usage

The application supports two location modes:

### Default Location

If no custom coordinates are provided, the application retrieves weather data for:

- **Location:** Nouaceur, Morocco
- **Institution:** Mohammed VI International Academy of Civil Aviation (AIAC)
- **Latitude:** 33.380806
- **Longitude:** -7.568556

### Custom Location

Users can enter their own latitude and longitude to retrieve weather data for a different location.

The application uses the provided coordinates to request the weather data from Open-Meteo.

## Data Collected

The application collects hourly weather data:

| Variable | Description |
|---|---|
| `time` | Timestamp of the weather observation/forecast |
| `temperature_2m` | Temperature at 2 meters above ground |
| `relative_humidity_2m` | Relative humidity at 2 meters above ground |

## Workflow

1. Collect weather data from Open-Meteo using the selected coordinates.
2. Validate the API response.
3. Save the original response in `data/raw/`.
4. Extract and transform the relevant weather variables using Pandas.
5. Save processed data in `data/processed/`.
6. Log the application's execution and errors.

## Data Storage

### Raw Data

Original API responses are stored in:

```text
data/raw/
```

### Processed Data

Processed weather data is stored in:

```text
data/processed/
```

Processed data contains the extracted weather information in a structured JSON format.

## Logging

The application uses Python's logging module to record execution information, warnings, and errors.

Logs are stored in:

```text
log/weather_app.log
```

Logs are also displayed in the terminal during execution.

## Dependencies

Dependencies are managed using `uv`.

To add a dependency:

```bash
uv add package_name
```

To synchronize the project environment:

```bash
uv sync
```

## API

Weather data is provided by [Open-Meteo](https://open-meteo.com/).

## License

This project was developed for educational purposes.
