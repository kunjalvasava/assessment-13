import http.client
import json
import ssl
ssl._create_default_https_context = ssl._create_unverified_context

city = input("Enter city name: ")
api_key = "91369589e695b18df21a5f16645a7f24"

conn = http.client.HTTPSConnection("api.openweathermap.org")
conn.request("GET", f"/data/2.5/weather?q={city}&appid={api_key}&units=metric")
response = conn.getresponse()
data = json.loads(response.read())

print("City:", data["name"])
print("Temperature:", data["main"]["temp"], "°C")
print("Weather:", data["weather"][0]["description"])