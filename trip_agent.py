"""Roamer trip planning agent using LangChain and Multiple LLM Providers"""
import os
from datetime import datetime, timedelta
from typing import Dict, Any
from langchain_core.prompts import PromptTemplate
from mcp_tools import WeatherTool, FlightTool, HotelTool, CityInfoTool

try:
    from langchain_google_genai import ChatGoogleGenerativeAI
except ImportError:
    ChatGoogleGenerativeAI = None

try:
    from langchain_groq import ChatGroq
except ImportError:
    ChatGroq = None


class TripPlanningAgent:
    """Agent for planning trips with LLM reasoning and real-time data"""
    
    def __init__(self, weather_api_key: str, llm_provider: str = "groq", 
                 google_api_key: str = None, groq_api_key: str = None, rapidapi_key: str = None):
        
        # Initialize LLM based on provider
        if llm_provider == "groq" and groq_api_key:
            if ChatGroq is None:
                raise ImportError("langchain-groq not installed. Run: pip install langchain-groq")
            self.llm = ChatGroq(
                model="llama-3.3-70b-versatile",
                groq_api_key=groq_api_key,
                temperature=0.7
            )
        elif llm_provider == "gemini" and google_api_key:
            if ChatGoogleGenerativeAI is None:
                raise ImportError("langchain-google-genai not installed")
            self.llm = ChatGoogleGenerativeAI(
                model="gemini-1.5-flash",
                google_api_key=google_api_key,
                temperature=0.7
            )
        else:
            raise ValueError(f"Invalid LLM provider or missing API key. Provider: {llm_provider}")
        
        self.weather_tool = WeatherTool(weather_api_key)
        self.flight_tool = FlightTool(rapidapi_key)
        self.hotel_tool = HotelTool(rapidapi_key)
        self.city_info_tool = CityInfoTool()
    
    def plan_trip(self, city: str, duration_days: int, month: str) -> Dict[str, Any]:
        """Plan a complete trip with all details"""
        
        # Get city information
        city_info = self.city_info_tool.get_city_info(city)
        
        # Get current weather
        current_weather = self.weather_tool.get_weather(city)
        
        # Get weather forecast
        forecast = self.weather_tool.get_forecast(city, duration_days)
        
        # Calculate travel dates
        travel_dates = self._calculate_travel_dates(month, duration_days)
        
        # Get flight options
        flights = self.flight_tool.search_flights("Your City", city, travel_dates["start"])
        
        # Get hotel options
        hotels = self.hotel_tool.search_hotels(
            city, 
            travel_dates["start"], 
            travel_dates["end"]
        )
        
        # Generate trip itinerary using LLM
        itinerary = self._generate_itinerary(city, duration_days, month)
        
        return {
            "city": city,
            "city_info": city_info,
            "current_weather": current_weather,
            "forecast": forecast,
            "travel_dates": travel_dates,
            "flights": flights,
            "hotels": hotels,
            "itinerary": itinerary
        }
    
    def _calculate_travel_dates(self, month: str, duration_days: int) -> Dict[str, str]:
        """Calculate travel dates based on month"""
        month_map = {
            "january": 1, "february": 2, "march": 3, "april": 4,
            "may": 5, "june": 6, "july": 7, "august": 8,
            "september": 9, "october": 10, "november": 11, "december": 12
        }
        
        month_num = month_map.get(month.lower(), 5)
        year = datetime.now().year
        if month_num < datetime.now().month:
            year += 1
        
        start_date = datetime(year, month_num, 15)
        end_date = start_date + timedelta(days=duration_days)
        
        return {
            "start": start_date.strftime("%Y-%m-%d"),
            "end": end_date.strftime("%Y-%m-%d"),
            "formatted": f"{start_date.strftime('%B %d, %Y')} to {end_date.strftime('%B %d, %Y')}"
        }
    
    def _generate_itinerary(self, city: str, duration_days: int, month: str) -> str:
        """Generate day-by-day itinerary using LLM"""
        
        prompt_template = PromptTemplate(
            input_variables=["city", "duration_days", "month"],
            template="""Create a detailed {duration_days}-day trip itinerary for {city} in {month}.

For each day, provide:
- Morning activities (with specific attractions/locations)
- Afternoon activities
- Evening activities
- Recommended dining options

Focus on must-see cultural sites, historical landmarks, and authentic local experiences.
Keep it concise but informative.

Itinerary:"""
        )
        
        prompt = prompt_template.format(
            city=city,
            duration_days=duration_days,
            month=month
        )
        
        response = self.llm.invoke(prompt)
        return response.content
