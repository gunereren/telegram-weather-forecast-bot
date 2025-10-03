import requests
from config import OPENWEATHER_API_KEY

response = requests.get(f"http://api.openweathermap.org/data/2.5/weather?q=samsun&appid={OPENWEATHER_API_KEY}&units=metrics")
data = response.json()

city = data["name"]
country = data["sys"]["country"]

weather_main = data["weather"][0]["main"]
weather_desc = data["weather"][0]["description"]

temp = data["main"]["temp"]
feels_like = data["main"]["feels_like"]
humidity = data["main"]["humidity"]

wind_speed = data["wind"]["speed"]
wind_deg = data["wind"]["deg"]

print(data)