# Hodos

*(formerly AI Trip Planning Agent)*

**Hodos** (Greek *hodós*: road, way; the root of "method") is an intelligent trip planning agent built with MCP (Model Context Protocol), Streamlit, LangChain, and Gemini AI that helps users plan trips by combining LLM reasoning with real-time data.

## Features

- 🌍 **City Information**: Cultural and historical significance
- 🌤️ **Weather Data**: Current weather and forecast during trip
- ✈️ **Flight Options**: Multiple flight choices with pricing
- 🏨 **Hotel Recommendations**: Curated hotel options with ratings
- 🗺️ **AI-Generated Itinerary**: Day-by-day trip plans using Gemini AI

## Tech Stack

- **Framework**: LangChain
- **LLM**: Google Gemini Pro
- **UI**: Streamlit
- **APIs**: OpenWeather API, Mock Flight/Hotel APIs

## Setup

1. **Install dependencies**:
```bash
pip install -r requirements.txt
```

2. **Configure API Keys**:
   - Copy `.env.example` to `.env`
   - Add your API keys:
     - `GOOGLE_API_KEY`: Get from [Google AI Studio](https://makersuite.google.com/app/apikey)
     - `OPENWEATHER_API_KEY`: Get from [OpenWeather](https://openweathermap.org/api)

3. **Run the application**:
```bash
streamlit run app.py
```

## Usage

### Sample Prompts

- "Plan a 3-day trip to Tokyo in May"
- "Plan a 2-day trip to Udaipur in May"

### Expected Output

For each trip plan, you'll receive:

1. **City Overview**: Cultural and historical significance paragraph
2. **Weather Information**: 
   - Current weather conditions
   - Forecast during your trip dates
3. **Travel Dates**: Calculated based on selected month
4. **Flight Options**: Multiple flights with pricing and timings
5. **Hotel Options**: Recommended hotels with ratings and amenities
6. **Trip Itinerary**: AI-generated day-by-day plan with activities

## Architecture

```
app.py              # Streamlit UI
trip_agent.py       # Main agent logic with LangChain
mcp_tools.py        # MCP tools for weather, flights, hotels
requirements.txt    # Python dependencies
.env               # API keys (create from .env.example)
```

## Extending Hodos

### Add Real Flight API

Replace mock data in `FlightTool` with Skyscanner or Amadeus API:

```python
# Example with RapidAPI Skyscanner
url = "https://skyscanner-api.p.rapidapi.com/v3/flights/live/search/create"
headers = {"X-RapidAPI-Key": self.api_key}
```

### Add Real Hotel API

Integrate Booking.com or Hotels.com API in `HotelTool`:

```python
# Example with Booking.com API
url = "https://booking-com.p.rapidapi.com/v1/hotels/search"
```

### Add More Cities

Extend `city_info_db` in `CityInfoTool.get_city_info()` with more destinations.

## Notes

- Flight and hotel data are currently mocked for demonstration
- Weather data is live via OpenWeather API
- Itinerary generation uses Gemini Pro LLM
- API keys can be entered via UI sidebar or `.env` file

## License

MIT
