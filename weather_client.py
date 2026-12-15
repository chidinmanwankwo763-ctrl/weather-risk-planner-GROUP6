"""Group 6: Weather Risk & Outdoor Activity Planner
Author: Victory Orumo
Adapted for the app by Chidinma Nwankwo: uses the project's own exceptions,
requests the hourly fields the app needs (UV and weather code), and fixes a typo.
"""

import requests

from exceptions import InvalidLocationError, NetworkError, APIResponseError


class WeatherClient:
    """Connects to Open-Meteo and retrieves weather information."""

    GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
    FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

    def get_coordinates(self, location):
        """Find the latitude and longitude of a location."""
        if not location:
            raise InvalidLocationError("No location was given.")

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
                raise InvalidLocationError(f"Location '{location}' was not found.")

            place = results[0]

            return {
                "name": place.get("name", location),
                "country": place.get("country", ""),
                "latitude": place.get("latitude"),
                "longitude": place.get("longitude")
            }

        except requests.exceptions.Timeout as error:
            raise NetworkError("The location request timed out.") from error

        except requests.exceptions.ConnectionError as error:
            raise NetworkError("No internet connection.") from error

        except requests.exceptions.HTTPError as error:
            raise APIResponseError("The location service returned an error.") from error

        except requests.exceptions.RequestException as error:
            raise NetworkError("Could not retrieve location coordinates.") from error

        except ValueError as error:       # response.json() failed
            raise APIResponseError("The location service sent invalid data.") from error

    def get_forecast(self, latitude, longitude, days=3):
        """Retrieve the hourly weather forecast using geographical coordinates."""

        try:
            params = {
                "latitude": latitude,
                "longitude": longitude,
                # the hourly fields our Forecast class and risk analyzer need
                "hourly": [
                    "temperature_2m",
                    "precipitation_probability",
                    "wind_speed_10m",
                    "uv_index",
                    "weather_code"
                ],
                "timezone": "auto",
                "forecast_days": days
            }

            response = requests.get(
                self.FORECAST_URL,
                params=params,
                timeout=15
            )
            response.raise_for_status()

            data = response.json()

            if "hourly" not in data:
                raise APIResponseError("Weather forecast data is incomplete.")

            return data

        except requests.exceptions.Timeout as error:
            raise NetworkError("The weather request timed out.") from error

        except requests.exceptions.ConnectionError as error:
            raise NetworkError("No internet connection.") from error

        except requests.exceptions.HTTPError as error:
            raise APIResponseError("The weather service returned an error.") from error

        except requests.exceptions.RequestException as error:
            raise NetworkError("Could not retrieve weather forecast.") from error

        except ValueError as error:       # response.json() failed
            raise APIResponseError("The weather service sent invalid data.") from error