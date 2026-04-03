import streamlit as st
import requests
import os
from dotenv import load_dotenv
import yt_dlp
import random

# ================= LOAD ENV & CONFIG =================
load_dotenv()
OPENWEATHER_API = os.getenv("OPENWEATHER_API")

st.set_page_config(page_title="Weather Music App", layout="wide", page_icon="🎵")

# ================= SESSION STATE (Memory Setup) =================
if 'favorites' not in st.session_state:
    st.session_state.favorites = []

if 'city_name' not in st.session_state:
    st.session_state.city_name = ""

# ================= ERA-BASED DATA BANK =================
MOODS = {
    "Rainy": {
        "90s": ["Rimjhim Gire Saawan", "Tip Tip Barsa Paani", "Koi Ladki Hai", "Ab Ke Saawan"],
        "Modern": ["Baarish (Half Girlfriend)", "Tum Hi Ho", "Cham Cham", "Ghanan Ghanan"]
    },
    "Hot": {
        "90s": ["Chaiyya Chaiyya", "Tan Tana Tan", "Oonchi Hai Building", "Muqabla"],
        "Modern": ["Kala Chashma", "Garmi", "Nacho Nacho", "Kar Gayi Chull"]
    },
    "Cold/Cloudy": {
        "90s": ["Tujhe Dekha Toh", "Pehla Nasha", "Ae Mere Humsafar", "Saathiya"],
        "Modern": ["Channa Mereya", "Bekhayali", "Kabira", "Agar Tum Saath Ho"]
    },
    "Clear": {
        "90s": ["Yun Hi Chala Chal", "Dil Chahta Hai", "Chura Ke Dil Mera", "Ole Ole"],
        "Modern": ["Ilahi", "Matargashti", "Apna Time Aayega", "Subah Subah"]
    },
    "Haze/Mist": {
        "90s": ["Tadap Tadap Ke", "Awarapan Banjarapan", "Sandese Aate Hai"],
        "Modern": ["Aadat (Jal)", "Tu Jaane Na", "Khamoshiyan", "Jiyein Kyun"]
    }
}

# ================= ADVANCED UI ENGINE (With Equalizer CSS) =================
def apply_premium_ui(weather_main, temp):
    if "rain" in weather_main or "drizzle" in weather_main or "thunderstorm" in weather_main:
        colors = "#283E51, #0A2342, #172a45"
    elif temp > 32:
        colors = "#FF4B2B, #FF416C, #f7b733"
    elif "cloud" in weather_main:
        colors = "#bdc3c7, #2c3e50, #4ca1af"
    elif "haze" in weather_main or "mist" in weather_main or "fog" in weather_main:
        colors = "#757F9A, #D7DDE8, #5c6c7b"
    elif temp < 20:
        colors = "#1e3c72, #2a5298, #6dd5ed"
    else:
        colors = "#1CB5E0, #000851, #2980B9"

    st.markdown(f"""
        <style>
        .stApp {{
            background: linear-gradient(-45deg, {colors});
            background-size: 400% 400%;
            animation: gradientBG 15s ease infinite;
            color: white;
        }}
        @keyframes gradientBG {{
            0% {{ background-position: 0% 50%; }}
            50% {{ background-position: 100% 50%; }}
            100% {{ background-position: 0% 50%; }}
        }}
        .glass-card {{
            background: rgba(255, 255, 255, 0.1);
            border-radius: 16px;
            box-shadow: 0 4px 30px rgba(0, 0, 0, 0.1);
            backdrop-filter: blur(10px);
            border: 1px solid rgba(255, 255, 255, 0.2);
            padding: 20px;
            margin-bottom: 20px;
            transition: transform 0.3s;
        }}
        .glass-card:hover {{ transform: translateY(-5px); border-color: rgba(255,255,255,0.5); }}
        
        /* 🔥 ANIMATED MUSIC EQUALIZER CSS 🔥 */
        .equalizer {{
            display: flex;
            align-items: flex-end;
            height: 25px;
            gap: 4px;
            margin-right: 15px;
        }}
        .bar {{
            width: 5px;
            background-color: #00FF87; /* Neon Green Color */
            animation: bounce 1s infinite ease-in-out;
            border-radius: 2px;
        }}
        .bar:nth-child(1) {{ animation-delay: 0.1s; height: 10px; }}
        .bar:nth-child(2) {{ animation-delay: 0.3s; height: 20px; }}
        .bar:nth-child(3) {{ animation-delay: 0.0s; height: 15px; }}
        .bar:nth-child(4) {{ animation-delay: 0.4s; height: 25px; }}
        .bar:nth-child(5) {{ animation-delay: 0.2s; height: 12px; }}
        
        @keyframes bounce {{
            0%, 100% {{ transform: scaleY(0.4); }}
            50% {{ transform: scaleY(1.2); }}
        }}
        </style>
        """, unsafe_allow_html=True)

# ================= HELPER FUNCTIONS =================
def fetch_auto_location():
    try:
        # Changed API to ipwhois which sometimes has better routing data in India
        res = requests.get("https://ipwhois.app/json/", timeout=5).json()
        if res.get("success") == True:
            st.session_state.city_name = res.get("city", "")
        else:
            st.error("Ad-blocker ya VPN ki wajah se track nahi hua.")
    except Exception as e:
        st.error("Network issue. Manually type kar do.")

@st.cache_data(ttl=300, show_spinner=False)
def fetch_weather(city):
    return requests.get(f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OPENWEATHER_API}&units=metric").json()

@st.cache_data(ttl=86400, show_spinner=False)
def fetch_audio(song_name):
    ydl_opts = {'format': 'bestaudio/best', 'quiet': True, 'noplaylist': True, 'default_search': 'ytsearch1'}
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(f"ytsearch1:bollywood {song_name} high quality audio", download=False)
            if 'entries' in info and len(info['entries']) > 0:
                return {"url": info['entries'][0]['url'], "title": info['entries'][0]['title'], "id": info['entries'][0]['id']}
    except:
        return None
    return None

def add_to_favorites(song_title, audio_url):
    if not any(fav['title'] == song_title for fav in st.session_state.favorites):
        st.session_state.favorites.append({"title": song_title, "url": audio_url})

# ================= SIDEBAR (FAVORITES) =================
with st.sidebar:
    st.markdown("## ❤️ My Favorites")
    if len(st.session_state.favorites) == 0:
        st.info("No liked songs yet. Click ❤️ on a song to save it here!")
    else:
        for fav in st.session_state.favorites:
            st.markdown(f"**{fav['title']}**")
            st.audio(fav['url'])
            st.divider()

# ================= MAIN APP =================
st.markdown("<h1>☁️ Weather Music App</h1>", unsafe_allow_html=True)

col1, col2, col3 = st.columns([2, 1, 1.5])
with col1:
    city_input = st.text_input("📍 Enter City", value=st.session_state.city_name, placeholder="e.g. Haldia, Kolkata...")
    if city_input != st.session_state.city_name:
        st.session_state.city_name = city_input

with col2:
    st.markdown("<br>", unsafe_allow_html=True) 
    st.button("📍 Auto-Detect", on_click=fetch_auto_location)

with col3:
    selected_era = st.select_slider("🎵 Choose Era", options=["90s", "Modern"], value="Modern")

if st.button("Analyze Weather & Generate Vibe 🚀", use_container_width=True):
    current_city = st.session_state.city_name
    
    if current_city:
        with st.spinner(f'Checking skies in {current_city}...'):
            res = fetch_weather(current_city)
            
            if res.get("cod") == 200:
                weather_main = res["weather"][0]["main"].lower()
                detailed_desc = res["weather"][0]["description"].title()
                temp = res["main"]["temp"]
                feels_like = res["main"]["feels_like"]
                humidity = res["main"]["humidity"]
                
                apply_premium_ui(weather_main, feels_like)
                
                if "rain" in weather_main or "drizzle" in weather_main or "thunderstorm" in weather_main: cat = "Rainy"
                elif "haze" in weather_main or "mist" in weather_main or "fog" in weather_main or "smoke" in weather_main: cat = "Haze/Mist"
                elif feels_like > 32 or (temp > 30 and humidity > 70): cat = "Hot"
                elif "cloud" in weather_main or feels_like < 20: cat = "Cold/Cloudy"
                else: cat = "Clear"
                
                st.markdown(f"""
                <div class="glass-card">
                    <h2>{current_city.capitalize()} weather is {detailed_desc} ({temp}°C)</h2>
                    <p style="font-size: 1.1em; opacity: 0.9;">Feels like {feels_like}°C | Era: {selected_era}</p>
                </div>
                """, unsafe_allow_html=True)
                
                st.markdown(f"### 🎧 Synced {selected_era} Tracks for {cat}")
                
                songs_list = MOODS[cat][selected_era]
                selected_songs = random.sample(songs_list, min(3, len(songs_list)))
                
                for song in selected_songs:
                    data = fetch_audio(song)
                    if data:
                        # 🔥 EQUALIZER & SONG TITLE LAYOUT 🔥
                        col_text, col_btn = st.columns([4, 1])
                        with col_text:
                            st.markdown(f"""
                            <div style="display: flex; align-items: center;">
                                <div class="equalizer">
                                    <div class="bar"></div><div class="bar"></div><div class="bar"></div><div class="bar"></div><div class="bar"></div>
                                </div>
                                <h4 style='margin:0;'>{data['title']}</h4>
                            </div>
                            """, unsafe_allow_html=True)
                        with col_btn:
                            st.button("❤️ Like", key=data['id'], on_click=add_to_favorites, args=(data['title'], data['url']))
                        
                        st.audio(data['url'])
                        st.markdown("<hr style='opacity: 0.2;'>", unsafe_allow_html=True)
            else:
                st.error("City not found. Please try again.")
    else:
        st.warning("Please enter a city or click Auto-Detect!")