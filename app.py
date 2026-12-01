"""Streamlit UI for Roamer, the AI trip planning agent"""
import streamlit as st
import os
from dotenv import load_dotenv
from trip_agent import TripPlanningAgent

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="Roamer - AI Trip Planner",
    page_icon="✈️",
    layout="wide"
)

# Title and description
st.title("✈️ Roamer")
st.markdown("Your AI trip planning agent. Plan your perfect trip with AI-powered recommendations and real-time data!")

# Sidebar for API keys
with st.sidebar:
    st.header("🔑 Configuration")
    
    llm_provider = st.selectbox(
        "LLM Provider",
        ["groq", "gemini"],
        help="Groq offers free API access with Llama models"
    )
    
    if llm_provider == "groq":
        llm_api_key = st.text_input(
            "Groq API Key (Free)",
            value=os.getenv("GROQ_API_KEY", ""),
            type="password",
            help="Get free API key from https://console.groq.com"
        )
    else:
        llm_api_key = st.text_input(
            "Google API Key (Gemini)",
            value=os.getenv("GOOGLE_API_KEY", ""),
            type="password",
            help="Get API key from https://aistudio.google.com/app/apikey"
        )
    
    weather_api_key = st.text_input(
        "OpenWeather API Key",
        value=os.getenv("OPENWEATHER_API_KEY", ""),
        type="password"
    )
    
    st.markdown("---")
    st.markdown("### 📝 Sample Prompts")
    st.markdown("- Plan a 3-day trip to Tokyo in May")
    st.markdown("- Plan a 2-day trip to Udaipur in May")

# Main content
col1, col2 = st.columns([2, 1])

with col1:
    city = st.text_input("🌍 Destination City", placeholder="e.g., Tokyo, Udaipur")

with col2:
    duration = st.number_input("📅 Duration (days)", min_value=1, max_value=14, value=3)

month = st.selectbox(
    "📆 Travel Month",
    ["January", "February", "March", "April", "May", "June",
     "July", "August", "September", "October", "November", "December"]
)

# Plan trip button
if st.button("🚀 Plan My Trip", type="primary"):
    if not llm_api_key or not weather_api_key:
        st.error("⚠️ Please provide API keys in the sidebar!")
    elif not city:
        st.error("⚠️ Please enter a destination city!")
    else:
        with st.spinner("🔍 Planning your perfect trip..."):
            try:
                # Initialize agent
                if llm_provider == "groq":
                    agent = TripPlanningAgent(
                        weather_api_key=weather_api_key,
                        llm_provider="groq",
                        groq_api_key=llm_api_key
                    )
                else:
                    agent = TripPlanningAgent(
                        weather_api_key=weather_api_key,
                        llm_provider="gemini",
                        google_api_key=llm_api_key
                    )
                
                # Plan trip
                trip_plan = agent.plan_trip(city, duration, month)
                
                # Display results
                st.success("✅ Trip plan generated successfully!")
                
                # City Information
                st.header(f"📍 About {trip_plan['city']}")
                st.write(trip_plan['city_info']['description'])
                
                # Weather Information
                st.header("🌤️ Weather Information")
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("Current Weather")
                    weather = trip_plan['current_weather']
                    if 'error' not in weather:
                        st.metric("Temperature", f"{weather['temperature']}°C")
                        st.metric("Feels Like", f"{weather['feels_like']}°C")
                        st.write(f"**Conditions:** {weather['description'].title()}")
                        st.write(f"**Humidity:** {weather['humidity']}%")
                        st.write(f"**Wind Speed:** {weather['wind_speed']} m/s")
                    else:
                        st.error(f"Weather data unavailable: {weather['error']}")
                
                with col2:
                    st.subheader("Forecast During Trip")
                    for forecast in trip_plan['forecast']:
                        if 'error' not in forecast:
                            st.write(f"**{forecast['date']}:** {forecast['temperature']}°C, {forecast['description'].title()}")
                
                # Travel Dates
                st.header("📅 Travel Dates")
                st.info(f"**{trip_plan['travel_dates']['formatted']}**")
                
                # Flight Options
                st.header("✈️ Flight Options")
                for idx, flight in enumerate(trip_plan['flights'], 1):
                    with st.expander(f"Flight {idx}: {flight['airline']} - {flight['price']}"):
                        col1, col2, col3 = st.columns(3)
                        col1.write(f"**Departure:** {flight['departure']}")
                        col2.write(f"**Arrival:** {flight['arrival']}")
                        col3.write(f"**Duration:** {flight['duration']}")
                        st.write(f"**Stops:** {flight['stops']}")
                
                # Hotel Options
                st.header("🏨 Hotel Options")
                for idx, hotel in enumerate(trip_plan['hotels'], 1):
                    with st.expander(f"Hotel {idx}: {hotel['name']} - {hotel['price_per_night']}/night"):
                        col1, col2 = st.columns(2)
                        col1.write(f"**Rating:** {'⭐' * int(hotel['rating'])} ({hotel['rating']})")
                        col2.write(f"**Location:** {hotel['location']}")
                        st.write(f"**Amenities:** {hotel['amenities']}")
                
                # Trip Itinerary
                st.header("🗺️ Trip Itinerary")
                st.markdown(trip_plan['itinerary'])
                
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                st.exception(e)

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using Streamlit, LangChain, and Gemini AI")
