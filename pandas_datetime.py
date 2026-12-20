import pandas as pd
import matplotlib.pyplot as plt

sensor_data = pd.DataFrame({
    "Date": [
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-02 09:00",
        "2026-12-02 10:00"
    ],
    "Temperature": [25, 30, 31, 29, 31],
    "Humidity": [65, 60, 58, 63, 61]
})

sensor_data["Date"] = pd.to_datetime(sensor_data["Date"])
sensor_data["Day"] = sensor_data["Date"].dt.day
sensor_data["Hour"] = sensor_data["Date"].dt.hour
sensor_data["Month"] = sensor_data["Date"].dt.month
sensor_data["Year"] = sensor_data["Date"].dt.year
sensor_data["Dateonly"] = sensor_data["Date"].dt.date

print(sensor_data)
print("\nDaily Avg Temp:\n", sensor_data.groupby("Dateonly")["Temperature"].mean())

sensor_data["Temperature"].plot(
    kind="hist", bins=5, title="Temperature Distribution", xlabel="Temperature", ylabel="Frequency"
)
plt.show()
