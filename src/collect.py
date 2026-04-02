import requests

def get_weather(past_days):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
	"latitude": -22.9064,
	"longitude": -43.1822,
	"hourly": "temperature_2m",
	"past_days": past_days,
	"forecast_days": 1,
    }

    response = requests.get(url, params=params)
    data = response.json()
    
    return data["hourly"]

