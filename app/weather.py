import requests
from config import OPENWEATHER_API_KEY

""" 
def get_weather(city):
    response = requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API_KEY}&units=metrics")
    data = response.json()
    message = f"{data['name']}, {data['sys']['country']} konumunda hava durumu şu şekilde:\nSıcaklık: {data['main']['temp'] - 273.15:.1f}°C (Hissedilen {data['main']['feels_like'] - 273.15:.1f}°C)\nNem: %{data['main']['humidity']}\nRüzgar: {data['wind']['speed'] * 3.6:.1f} km/h"
    return message """


def get_weather(city):
    try:
        response = requests.get(
            f"http://api.openweathermap.org/data/2.5/weather",
            params={
                "q": city,
                "appid": OPENWEATHER_API_KEY,
                "units": "metric"
            },
            timeout=10  # isteğin zaman aşımı 10 saniye
        )

        # HTTP durum kodunu kontrol et
        if response.status_code == 200:
            data = response.json()
            message = (
                f"📍{data['name']}, {data['sys']['country']} konumunda hava durumu:\n"
                f"🌡️Sıcaklık: {data['main']['temp']:.1f}°C (Hissedilen {data['main']['feels_like']:.1f}°C)\n"
                f"💧Nem: %{data['main']['humidity']}\n"
                f"💨Rüzgar: {data['wind']['speed'] * 3.6:.1f} km/h"
            )
            return message
        elif response.status_code == 404:
            return "Şehir bulunamadı. Lütfen geçerli bir şehir adı girin."
        elif response.status_code == 401:
            return "API anahtarı geçersiz veya yetkisiz erişim."
        else:
            return f"Hata oluştu! HTTP durum kodu: {response.status_code}"

    except requests.exceptions.Timeout:
        return "İstek zaman aşımına uğradı. Lütfen tekrar deneyin."
    except requests.exceptions.RequestException as e:
        return f"Bir hata oluştu: {e}"
