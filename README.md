# WeatherAgent

A simple Streamlit web app to get the current temperature of any place on Earth. Enter a location in the search box and view the latest temperature using data from a free weather API.

## Features
- Search for any place and get its current temperature
- User-friendly Streamlit interface
- Uses free weather API (e.g., OpenWeatherMap)
- Modular code structure
- Unit tests for API logic

## Folder Structure
```
WeatherAgent/
│
├── app/
│   ├── __init__.py
│   ├── main.py           # Streamlit app entry point
│   ├── weather.py        # API interaction logic
│   └── utils.py          # Helper functions (if needed)
│
├── tests/
│   └── test_weather.py   # Unit tests for weather API logic
│
├── .gitignore
├── requirements.txt      # For venv/pip users
├── environment.yml       # For conda users (optional)
├── README.md
```

## Setup Instructions

### 1. Clone the repository
```
git clone <repo-url>
cd WeatherAgent
```

### 2. Set up a virtual environment
#### Using venv (recommended for most users)
```
python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate # On Mac/Linux
```
#### Using conda (optional)
```
conda env create -f environment.yml
conda activate weatheragent
```

### 3. Install dependencies
```
pip install -r requirements.txt
```

### 4. Get a free API key
- Sign up at [OpenWeatherMap](https://openweathermap.org/api) or another free weather API provider
- Add your API key to a `.env` file or directly in `weather.py` (see code comments)

### 5. Run the Streamlit app
```
streamlit run app/main.py
```

### 6. Run tests
```
pytest tests/
```

## Tools Used
- Python
- Streamlit
- requests
- pytest
- venv or conda

## Notes
- Make sure to add your API key before running the app.
- For best practices, keep your API key secure and do not commit it to version control.
- For additional features, consider adding error handling, input validation, and more weather details.

---

Feel free to contribute or suggest improvements!
