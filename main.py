from fastapi import FastAPI, HTTPException
from weather_service import fetch_weather

app = FastAPI()

@app.get("/weather")
def get_weather(city: str):
    weather = fetch_weather(city)

    if not weather:
        raise HTTPException(status_code=404, detail="City not found")
    
    return weather