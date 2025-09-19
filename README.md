Weather Anomaly Detection and Forecasting
This project generates synthetic daily temperature data over two years with injected extreme weather anomalies. It detects temperature anomalies using rolling statistics with user-configurable window size and sensitivity, forecasts anomaly alerts within a specified future horizon, and provides safety recommendations based on detected risk levels.

Features
Synthetic daily temperature dataset with seasonality, noise, and injected extreme weather anomalies (spikes and drops).

Anomaly detection based on rolling mean and standard deviation with adjustable window size and sensitivity multiplier.

Forecasting of anomaly alerts for a user-defined future period.

Risk level assessment (Low, Medium, High) based on anomaly frequency in the forecast window.

Safety recommendations based on assessed risk.

Visualization of temperature data with anomaly thresholds and detected anomaly points.

Requirements
Python 3.x

pandas

numpy

matplotlib

Install necessary packages by:

bash
pip install pandas numpy matplotlib
Usage
Run the script
Generates synthetic weather data saved as synthetic_weather_data_long.csv.

User inputs

Detection window size in days (between 2 and 30).

Sensitivity multiplier for anomaly thresholds (positive float).

Number of days ahead to forecast anomalies (positive integer up to dataset length).

Output

List of dates with detected extreme temperature anomalies in the forecast period.

Assessed risk level based on anomaly frequency.

Safety recommendations tailored to the risk level.

Visualizations

Time series plot of daily temperature including rolling upper and lower thresholds.

Anomaly points highlighted in red.

Files
synthetic_weather_data_long.csv: Synthetic temperature data in long format.

Python script: Full code for data simulation, anomaly detection, forecasting, risk assessment, and visualization.

Notes
Anomaly detection uses symmetric thresholds around rolling mean; increasing sensitivity detects more anomalies.

Forecast period alerts are based on recent anomaly occurrences and may guide preparatory actions.

Visualization requires graphical display support.