☁️ Weather Music App 🎵

An intelligent and interactive Weather-Based Music Recommendation Web Application built with Streamlit and Python.
The app analyzes real-time weather conditions and automatically suggests era-based Bollywood songs (90s or Modern) to match the mood of the weather, creating a perfect vibe experience.

🧠 About the Project

Weather Music App is a smart web application that detects the current weather of any city and generates music recommendations based on weather mood such as Rainy, Hot, Cold, Clear, or Haze.

It integrates OpenWeather API, YouTube audio extraction, and dynamic UI to create a smooth and interactive experience where users can listen to songs directly in the browser.

🎯 Goal:
To provide a mood-based music experience by combining weather data and AI-driven UI interaction in a simple and user-friendly interface.

🚀 Features
🌍 Enter City or Auto-Detect Location
☁️ Real-time Weather Detection using OpenWeather API
🎵 Weather-based Music Recommendation
🎧 Era Selection (90s / Modern)
🔊 Direct Audio Streaming using YouTube extraction
❤️ Favorite Songs Sidebar
🎨 Dynamic Animated Gradient UI
📊 Weather Categories (Rainy, Hot, Cold, Clear, Haze)
⚡ Fast and Interactive Streamlit Interface
🎶 Music Equalizer Animation
🛠️ Tech Stack

Frontend Framework: Streamlit
Backend: Python
Weather API: OpenWeather API
Audio Source: YouTube (yt-dlp)
Environment Config: python-dotenv

Core Libraries:

streamlit → Web interface
requests → Weather API & location fetch
python-dotenv → API key management
yt-dlp → YouTube audio extraction
random → Song selection logic
os → Environment handling
📂 Project Structure
.
├── app.py              # Main Streamlit application
├── .env                # API keys (not uploaded to GitHub)
├── requirements.txt    # Dependencies
└── README.md           # Project documentation
🌦️ How It Works
User enters city or clicks Auto-Detect
App fetches weather using OpenWeather API
Weather is categorized into mood (Rainy/Hot/Cold/Clear/Haze)
User selects music era (90s or Modern)
App fetches songs from YouTube using yt-dlp
Songs are played directly in Streamlit audio player
User can like and save songs in Favorites
🔑 API Setup

Create a .env file and add:

OPENWEATHER_API=your_api_key_here

Get API key from:

https://openweathermap.org/api

⚙️ Installation
1️⃣ Clone Repository
git clone https://github.com/your-username/weather-music-app.git
cd weather-music-app
2️⃣ Install Dependencies
pip install -r requirements.txt
3️⃣ Add API Key

Create .env file and add OpenWeather API key.

▶️ Run the App
streamlit run app.py

App will run on:

http://localhost:8501
🎯 Use Cases
Mood-based music recommendation
Weather-based entertainment app
Streamlit project for portfolio
API integration learning project
Music and weather data visualization
