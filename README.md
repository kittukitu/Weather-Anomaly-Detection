🌦️ Weather Anomaly Detection AI

An AI-powered system that detects weather anomalies (temperature, humidity, wind speed, precipitation) and provides safety alerts, mitigation strategies, and explanations using Google Gemini API.

🚀 Features

Accepts weather indicators:

🌡️ Temperature (°C)

💧 Humidity (%)

🌬️ Wind Speed (km/h)

☔ Precipitation (mm)

Computes an Anomaly Score and categorizes anomaly levels:

Low ✅

Medium ⚠️

High 🔴

Generates:

🚨 Safety alerts

🛠️ Mitigation strategies

🧠 Professional AI explanations

🛠️ Installation

Clone repo / save script

git clone https://github.com/your-repo/weather-anomaly-ai.git
cd weather-anomaly-ai


Install dependencies

pip install google-generativeai argparse numpy pandas


Set up Gemini API
Replace with your key in the script:

genai.configure(api_key="YOUR_GEMINI_API_KEY")

▶️ Usage
Option 1: With CLI Arguments
python anomaly_detector.py --temperature 34 --humidity 70 --wind_speed 25 --precipitation 10

Option 2: Interactive Input
python anomaly_detector.py


It will prompt:

Enter Temperature (°C): 30
Enter Humidity (%): 65
Enter Wind Speed (km/h): 20
Enter Precipitation (mm): 15

📊 Example Output
📊 Weather Anomaly Detection Results
Anomaly Score: 0.92
Anomaly Level: Medium
Safety & Mitigation Strategy: Avoid outdoor activities, ensure hydration, and monitor weather updates.

AI Explanation:
The detected anomaly is moderate due to high humidity and increased wind speed. 
Precautionary measures reduce health risks and improve preparedness.

📌 Tech Stack

Python 3.8+

Google Gemini API

argparse, NumPy, Pandas