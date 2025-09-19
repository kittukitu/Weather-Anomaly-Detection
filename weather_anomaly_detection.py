import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import timedelta
import warnings
warnings.filterwarnings("ignore")

# --- Step 1: Synthetic weather data generation (daily temperature) ---
np.random.seed(42)
days = 730  # Two years daily data
dates = pd.date_range(start='2023-01-01', periods=days, freq='D')

# Normal daily temperature with seasonality
base_temp = 20 + 10 * np.sin(2 * np.pi * dates.dayofyear / 365)  # yearly seasonality

# Random normal noise
noise = np.random.normal(0, 2, days)

# Combine base temperature and noise
temp = base_temp + noise

# Convert to mutable numpy array for anomaly injection
temp = temp.values.copy()

# Introduce anomalies: sudden spikes or drops in temperature to simulate extreme weather
anomaly_indices = np.random.choice(len(temp), size=15, replace=False)
temp[anomaly_indices] += np.random.choice([10, -10, 15, -15], size=15)

data = pd.DataFrame({
    'date': dates,
    'temperature_C': temp
})

# Convert data to long format for extensibility
data_long = pd.melt(data, id_vars=['date'], var_name='measurement', value_name='value')

data_long.to_csv("synthetic_weather_data_long.csv", index=False)
print("Synthetic weather dataset saved as 'synthetic_weather_data_long.csv'.")

# --- Step 2: Anomaly detection using rolling statistics on temperature ---
ts = data.set_index('date')['temperature_C']
ts.index.freq = 'D'

def detect_anomalies(series, window=7, sensitivity=3):
    rolling_mean = series.rolling(window=window, center=True).mean()
    rolling_std = series.rolling(window=window, center=True).std()
    upper_bound = rolling_mean + sensitivity * rolling_std
    lower_bound = rolling_mean - sensitivity * rolling_std
    anomalies = (series > upper_bound) | (series < lower_bound)
    return anomalies, upper_bound, lower_bound

# --- User inputs for detection ---
while True:
    try:
        window_size = int(input("Enter detection window size in days (e.g., 7): "))
        if window_size <= 1 or window_size > 30:
            print("Window size should be between 2 and 30.")
            continue
        break
    except Exception:
        print("Invalid input. Enter an integer between 2 and 30.")

while True:
    try:
        sensitivity = float(input("Enter sensitivity multiplier for anomaly detection (e.g., 3): "))
        if sensitivity <= 0:
            print("Sensitivity must be positive.")
            continue
        break
    except Exception:
        print("Invalid input. Enter a positive number.")

# Detect anomalies per user parameters
anomalies, upper_bound, lower_bound = detect_anomalies(ts, window=window_size, sensitivity=sensitivity)

# Replace NaNs with False before assignment
data['anomaly'] = anomalies.fillna(False)

# --- Step 3: Forecast period input and alerts ---
while True:
    try:
        forecast_days = int(input(f"Enter number of days to forecast anomalies ahead (max {days}): "))
        if forecast_days <= 0 or forecast_days > days:
            print(f"Enter a positive integer less than or equal to {days}.")
            continue
        break
    except Exception:
        print("Invalid input. Try again.")

# Get recent forecast_days data slice
recent_data = data.tail(forecast_days)

# Fill NaNs in anomaly mask in recent_data to avoid filtering errors
recent_data['anomaly'] = recent_data['anomaly'].fillna(False)

alerts = recent_data[recent_data['anomaly']]
alert_dates = alerts['date'].dt.strftime('%Y-%m-%d').tolist()

risk_level = "Low"
if len(alerts) > forecast_days * 0.2:
    risk_level = "High"
elif len(alerts) > forecast_days * 0.1:
    risk_level = "Medium"

if risk_level == "High":
    safety_rec = "High risk of extreme weather. Advise immediate preparations and emergency plans."
elif risk_level == "Medium":
    safety_rec = "Medium risk. Stay alert for sudden weather changes."
else:
    safety_rec = "Low risk. Normal precautions advised."

print("\nExtreme Weather Alerts Dates:")
print(alert_dates if alert_dates else "No anomalies detected in forecast period.")

print(f"\nRisk Level: {risk_level}")
print(f"Safety Recommendations: {safety_rec}")

# --- Step 4: Visualization ---
anomaly_mask = data['anomaly'].fillna(False)

plt.figure(figsize=(14,6))
plt.plot(data['date'], data['temperature_C'], label='Daily Temperature (C)')
plt.plot(data['date'], upper_bound, 'r--', label='Upper Threshold')
plt.plot(data['date'], lower_bound, 'r--', label='Lower Threshold')
plt.scatter(data.loc[anomaly_mask, 'date'], data.loc[anomaly_mask, 'temperature_C'], color='red', label='Anomalies')
plt.xlabel('Date')
plt.ylabel('Temperature (°C)')
plt.title('Temperature Anomaly Detection')
plt.legend()
plt.tight_layout()
plt.show()
