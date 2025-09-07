import argparse
import google.generativeai as genai
import numpy as np
import pandas as pd

# 🔑 Configure Gemini
genai.configure(api_key="AIzaSyC2EVCSgC-DRWVunkKi7Ro0J1upoN3UglE")
model = genai.GenerativeModel("gemini-1.5-flash")


def detect_anomaly(temperature, humidity, wind_speed, precipitation):
    try:
        # ⚡ Simple anomaly scoring (0 = normal, 1 = extreme)
        score = (
            np.abs(temperature - 25) / 40 +
            np.abs(humidity - 50) / 100 +
            wind_speed / 50 +
            precipitation / 100
        )
        anomaly_level = "High" if score > 1.2 else "Medium" if score > 0.7 else "Low"

        prompt = f"""
        You are an AI weather risk analyst.
        Given the following weather inputs:

        - Temperature: {temperature} °C
        - Humidity: {humidity} %
        - Wind Speed: {wind_speed} km/h
        - Precipitation: {precipitation} mm
        - Anomaly Score: {score:.2f} ({anomaly_level})

        Provide:
        1. A safety alert and mitigation strategy for the detected anomaly level.
        2. A professional explanation of why this alert is appropriate.
        """

        response = model.generate_content(prompt)
        ai_text = response.text if response else "❌ No response from AI"

        parts = ai_text.split("\n", 1)
        strategy = parts[0].strip() if parts else "Not generated"
        explanation = parts[1].strip() if len(parts) > 1 else ai_text

        print("\n📊 Weather Anomaly Detection Results")
        print(f"Anomaly Score: {score:.2f}")
        print(f"Anomaly Level: {anomaly_level}")
        print(f"Safety & Mitigation Strategy: {strategy}")
        print("\nAI Explanation:")
        print(explanation)

    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Weather Anomaly Detection AI (Terminal Version)")
    parser.add_argument("--temperature", type=float, help="Temperature in °C")
    parser.add_argument("--humidity", type=float, help="Humidity in %")
    parser.add_argument("--wind_speed", type=float, help="Wind Speed in km/h")
    parser.add_argument("--precipitation", type=float, help="Precipitation in mm")

    args = parser.parse_args()

    # Interactive inputs if not provided
    temperature = args.temperature if args.temperature is not None else float(input("Enter Temperature (°C): "))
    humidity = args.humidity if args.humidity is not None else float(input("Enter Humidity (%): "))
    wind_speed = args.wind_speed if args.wind_speed is not None else float(input("Enter Wind Speed (km/h): "))
    precipitation = args.precipitation if args.precipitation is not None else float(input("Enter Precipitation (mm): "))

    detect_anomaly(temperature, humidity, wind_speed, precipitation)
