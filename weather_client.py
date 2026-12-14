import requests


class WeatherClient:
    """Connects to Open-Meteo and retrieves weather information."""

    GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
    FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

    def get_coordinates(self, location):
        """Find the latitude and longitude of a location."""

        try:
            params = {
                "name": location,
                "count": 1,
                "language": "en",
                "format": "json"
            }

            response = requests.get(
                self.GEOCODING_URL,
                params=params,
                timeout=10
            )
            response.raise_for_status()

            data = response.json()
            results = data.get("results")

            if not results:
                raise ValueError(f"Location '{location}' was not found.")

            place = results[0]

            return {
                "name": place.get("name"),
                "country": place.get("country"),
                "latitude": place.get("latitude"),
                "longitude": place.get("longitude")
            }

        except requests.exceptions.Timeout as error:
            raise ConnectionError("The location request timed out.") from error

        except requests.exceptions.RequestException as error:
            raise ConnectionError("Could not retrieve location coordinates.") from error

    def get_forecast(self, latitude, longitude):
        """Retrieve the weather forecast using geographical coordinates."""

        try:
            params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": [
                    "temperature_2m",
                    "relative_humidity_2m",
                    "precipitation",
                    "rain",
                    "wind_speed_10m",
                    "weather_code"
                ],
                "hourly": [
                    "temperature_2m",
                    "precipitation_probability",
                    "precipitation",
                    "wind_speed_10m"
                ],
                "daily": [
                    "temperature_2m_max",
                    "temperature_2m_min",
                    "precipitation_probability_max",
                    "sunrise",
                    "sunset"
                ],
                "timezone": "auto",
                "forecast_days": 7
            }

            response = requests.get(
                self.FORECAST_URL,
                params=params,
                timeout=15
            )
            response.raise_for_status()

            data = response.json()

            if "current" not in data or "hourly" not in data:
                raise ValueError("Weather forecast data is incomplete.")

            return data

        except requests.exceptions.Timeout as error:
            raise ConnectionError("The weather request timed out.") from error

        except requests.exceptions.RequestException as error:
            raise ConnectionError("Could not retrieve weather forecast.") from errors