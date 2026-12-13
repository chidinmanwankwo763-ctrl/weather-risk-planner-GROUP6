class Forecast:
    def __init__(self, raw_data):
        # Store the raw weather data
        self.raw_data = raw_data

    def get_hourly_data(self):
        # Get hourly weather information
        hourly = self.raw_data.get("hourly", {})

        if not hourly:
            return []

        times = hourly.get("time", [])
        hourly_data = []

        # Organize weather information for each hour
        for i in range(len(times)):
            hour_data = {}

            for key, values in hourly.items():
                if isinstance(values, list) and i < len(values):
                    hour_data[key] = values[i]

            hourly_data.append(hour_data)

        return hourly_data

    
    def get_hour(self, index):
        hourly_data = self.get_hourly_data()

        if index < 0 or index >= len(hourly_data):
            return None

        return hourly_data[index]


    def summary(self):
        hourly_data = self.get_hourly_data()

        if not hourly_data:
            return "No weather forecast data available."

        temperatures = []
        rain_chances = []
        wind_speeds = []

        for hour in hourly_data:
            if hour.get("temperature_2m") is not None:
                temperatures.append(hour["temperature_2m"])

            if hour.get("precipitation_probability") is not None:
                rain_chances.append(hour["precipitation_probability"])

            if hour.get("wind_speed_10m") is not None:
                wind_speeds.append(hour["wind_speed_10m"])

        result = "Weather Forecast Summary:\n"
        result += f"Total forecast hours: {len(hourly_data)}\n"

        if temperatures:
            average = sum(temperatures) / len(temperatures)
            result += f"Average temperature: {average:.1f}°C\n"

        if rain_chances:
            result += f"Highest rain probability: {max(rain_chances)}%\n"

        if wind_speeds:
            result += f"Highest wind speed: {max(wind_speeds)} km/h\n"

        return result

    

