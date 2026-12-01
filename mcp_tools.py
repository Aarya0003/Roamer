"""MCP Tools for Roamer (trip planning agent)"""
import os
import requests
from datetime import datetime, timedelta
from typing import Dict, Any, List


class WeatherTool:
    """Tool for fetching weather data"""
    
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5"
    
    def get_weather(self, city: str) -> Dict[str, Any]:
        """Get current weather for a city"""
        try:
            url = f"{self.base_url}/weather"
            params = {
                "q": city,
                "appid": self.api_key,
                "units": "metric"
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            return {
                "temperature": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "description": data["weather"][0]["description"],
                "humidity": data["main"]["humidity"],
                "wind_speed": data["wind"]["speed"]
            }
        except Exception as e:
            return {"error": str(e)}
    
    def get_forecast(self, city: str, days: int = 5) -> List[Dict[str, Any]]:
        """Get weather forecast for a city"""
        try:
            url = f"{self.base_url}/forecast"
            params = {
                "q": city,
                "appid": self.api_key,
                "units": "metric",
                "cnt": days * 8  # 8 forecasts per day (3-hour intervals)
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            forecasts = []
            for item in data["list"][::8]:  # Get one forecast per day
                forecasts.append({
                    "date": item["dt_txt"].split()[0],
                    "temperature": item["main"]["temp"],
                    "description": item["weather"][0]["description"]
                })
            
            return forecasts
        except Exception as e:
            return [{"error": str(e)}]


class FlightTool:
    """Tool for fetching flight data (mock implementation)"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key
    
    def search_flights(self, origin: str, destination: str, date: str) -> List[Dict[str, Any]]:
        """Search for flights (mock data for demonstration)"""
        # In production, integrate with Skyscanner or similar API
        return [
            {
                "airline": "Air India",
                "departure": "08:00 AM",
                "arrival": "02:30 PM",
                "duration": "6h 30m",
                "price": "$450",
                "stops": "Non-stop"
            },
            {
                "airline": "IndiGo",
                "departure": "11:30 AM",
                "arrival": "06:00 PM",
                "duration": "6h 30m",
                "price": "$380",
                "stops": "Non-stop"
            },
            {
                "airline": "Vistara",
                "departure": "03:45 PM",
                "arrival": "10:15 PM",
                "duration": "6h 30m",
                "price": "$420",
                "stops": "Non-stop"
            }
        ]


class HotelTool:
    """Tool for fetching hotel data (mock implementation)"""
    
    def __init__(self, api_key: str = None):
        self.api_key = api_key
    
    def search_hotels(self, city: str, checkin: str, checkout: str) -> List[Dict[str, Any]]:
        """Search for hotels (mock data for demonstration)"""
        # In production, integrate with Booking.com API or similar
        hotels_db = {
            "Tokyo": [
                {
                    "name": "Tokyo Grand Hotel",
                    "rating": 4.5,
                    "price_per_night": "$180",
                    "location": "Shibuya",
                    "amenities": "WiFi, Breakfast, Gym"
                },
                {
                    "name": "Sakura Inn",
                    "rating": 4.2,
                    "price_per_night": "$120",
                    "location": "Shinjuku",
                    "amenities": "WiFi, Breakfast"
                }
            ],
            "Udaipur": [
                {
                    "name": "Lake Palace Hotel",
                    "rating": 4.8,
                    "price_per_night": "$250",
                    "location": "Lake Pichola",
                    "amenities": "WiFi, Breakfast, Pool, Spa"
                },
                {
                    "name": "Rajputana Heritage",
                    "rating": 4.3,
                    "price_per_night": "$90",
                    "location": "City Center",
                    "amenities": "WiFi, Breakfast, Pool"
                }
            ]
        }
        
        return hotels_db.get(city, [
            {
                "name": f"{city} Central Hotel",
                "rating": 4.0,
                "price_per_night": "$100",
                "location": "City Center",
                "amenities": "WiFi, Breakfast"
            }
        ])


class CityInfoTool:
    """Tool for fetching city information"""
    
    def get_city_info(self, city: str) -> Dict[str, str]:
        """Get cultural and historical information about a city"""
        city_info_db = {
            "Tokyo": {
                "description": "Tokyo, Japan's bustling capital, seamlessly blends ancient traditions with cutting-edge modernity. Home to historic temples like Senso-ji, the serene Imperial Palace gardens, and vibrant neighborhoods like Shibuya and Harajuku, Tokyo offers a unique cultural experience. The city's rich history as the seat of the Tokugawa shogunate and its transformation into a global metropolis make it a fascinating destination where centuries-old shrines stand alongside futuristic skyscrapers, embodying the harmonious coexistence of tradition and innovation."
            },
            "Udaipur": {
                "description": "Udaipur, the 'City of Lakes' in Rajasthan, India, is a jewel of Rajput heritage and architectural splendor. Founded in 1559 by Maharana Udai Singh II, this romantic city is renowned for its stunning palaces, including the iconic Lake Palace floating on Lake Pichola, and the majestic City Palace complex. Udaipur's rich cultural tapestry is woven with tales of valor, royal grandeur, and artistic excellence, evident in its intricate miniature paintings, traditional crafts, and vibrant festivals that celebrate its glorious past as the capital of the Mewar kingdom."
            }
        }
        
        return city_info_db.get(city, {
            "description": f"{city} is a fascinating destination with rich cultural heritage and historical significance worth exploring."
        })
