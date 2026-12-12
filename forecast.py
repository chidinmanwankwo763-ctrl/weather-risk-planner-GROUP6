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

    

