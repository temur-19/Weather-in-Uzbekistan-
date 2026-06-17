from fastapi import BackgroundTasks, FastAPI, APIRouter
from dotenv import load_dotenv
import os
import requests

load_dotenv()
API_KEY = os.getenv("api_key")


user_router = APIRouter()
weather_router = APIRouter()



@weather_router.get("/info")
def get_weather_info(city: str):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    print("STATUS:", response.status_code)
    print("TEXT:", response.text)

    if response.status_code == 200:
        data = response.json()
        weather_info = {
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "description": data["weather"][0]["description"]
        }
        return weather_info
    else:
        return {"error": "Failed to fetch weather information."}
    
