"""Group 6: Weather Risk & Outdoor Activity Planner
Author: Alfred Dakwal
"""

class RecommendationEngine:

    def best_time(self, forecast, activity):
        """Recommend a suitable time using hourly rain and wind data."""
        hours = forecast.get("hourly", [])

        if not hours:
            return "No hourly forecast data available."

        best_hour = min(
            hours,
            key=lambda hour: hour.get("precipitation_probability", 100)
                             + hour.get("wind_speed_10m", 100)
        )

        return f"Best time for {activity}: {best_hour.get('time', 'available forecast period')}"

    def safety_advice(self, forecast, activity, risk_level):
        """Give safety advice based on the assessed risk level."""
        advice = {
            "safe": f"{activity} can proceed. Continue monitoring the weather.",
            "manageable": f"Take precautions before doing {activity}.",
            "risky": f"Consider postponing {activity}.",
            "avoid": f"Do not do {activity} under these conditions."
        }

        message = advice.get(risk_level.lower(), "Unknown risk level. Check the forecast.")
        return message

    def packing_checklist(self, forecast, activity):
        """Suggest items based on weather and the selected activity."""
        items = ["Drinking water", "Charged phone", "First-aid kit"]

        rain = forecast.get("precipitation_probability", 0)
        temperature = forecast.get("temperature_2m", 25)
        uv = forecast.get("uv_index", 0)

        if rain >= 40:
            items.append("Raincoat")
        if temperature >= 32:
            items.append("Extra water and light clothing")
        if temperature <= 10:
            items.append("Warm clothing")
        if uv >= 4:
            items.extend(["Sunscreen", "Sunglasses", "Hat"])

        if activity.lower() == "hiking":
            items.extend(["Hiking shoes", "Backpack"])
        elif activity.lower() == "cycling":
            items.extend(["Helmet", "Reflective clothing"])
        elif activity.lower() == "swimming":
            items.extend(["Swimwear", "Towel"])

        return items
