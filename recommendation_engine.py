"""Group 6: Weather Risk & Outdoor Activity Planner
Author: Alfred Dakwal
Adapted for the app by Chidinma Nwankwo: the forecast is now a Forecast object,
methods take a date, and the return types match what app.py expects.
"""


class RecommendationEngine:

    def best_time(self, forecast, activity, date=None):
        """Recommend a suitable time using hourly rain and wind data.

        Returns a dictionary: {"time": "...", "reason": "..."}
        """
        if date is None:
            date = forecast.get_dates()[0]          # default to the first day

        # only look at daytime hours (06:00 to 20:00) of the chosen date
        hours = [h for h in forecast.get_hours_for_date(date)
                 if 6 <= int(h["time"][11:13]) <= 20]
        if not hours:
            return {"time": "Not available", "reason": "No hourly forecast data available."}

        # Alfred's idea: the best hour has the lowest rain chance + wind speed
        best_hour = min(
            hours,
            key=lambda hour: hour["rain_probability"] + hour["wind_speed"]
        )

        start = int(best_hour["time"][11:13])
        reason = (f"Lowest rain chance ({best_hour['rain_probability']}%) "
                  f"and wind ({best_hour['wind_speed']} km/h) for {activity}.")
        return {"time": f"{start:02d}:00 - {start + 1:02d}:00", "reason": reason}

    def safety_advice(self, forecast, activity, risk_level, date=None):
        """Give safety advice based on the risk level and the weather.

        Returns a list of sentences.
        """
        summary = forecast.summary(date)

        # Alfred's messages, one for each risk level
        levels = {
            "safe": f"{activity} can proceed. Continue monitoring the weather.",
            "manageable": f"Take precautions before doing {activity}.",
            "risky": f"Consider postponing {activity}.",
            "avoid": f"Do not do {activity} under these conditions."
        }
        advice = [levels.get(risk_level.lower(), "Unknown risk level. Check the forecast.")]

        # extra advice from the actual weather values
        if "thunder" in summary["conditions"].lower():
            advice.append("Thunderstorm expected: stay indoors during lightning.")
        if summary["max_rain_probability"] >= 40:
            advice.append("Rain is likely: carry rain protection and avoid slippery ground.")
        if summary["max_temperature"] >= 34:
            advice.append("Very hot: drink water often and rest in the shade.")
        elif summary["max_temperature"] >= 31:
            advice.append("Warm weather: stay hydrated.")
        if summary["max_uv_index"] >= 6:
            advice.append("Strong sun: wear sunscreen and avoid midday hours.")
        if summary["max_wind_speed"] >= 35:
            advice.append("Strong winds: secure loose items and avoid open areas.")
        return advice

    def packing_checklist(self, forecast, activity, date=None):
        """Suggest items based on weather and the selected activity."""
        summary = forecast.summary(date)
        items = ["Drinking water", "Charged phone", "First-aid kit"]

        rain = summary["max_rain_probability"]
        temperature = summary["max_temperature"]
        coldest = summary["min_temperature"]
        uv = summary["max_uv_index"]

        if rain >= 40:
            items.append("Raincoat")
        if temperature >= 32:
            items.append("Extra water and light clothing")
        if coldest <= 18:
            items.append("Light jacket")
        if uv >= 4:
            items.extend(["Sunscreen", "Sunglasses", "Hat"])

        # items for each of our six activities
        activity_items = {
            "football": ["Football boots", "Shin guards"],
            "jogging": ["Running shoes", "Earphones"],
            "farming": ["Gloves", "Rubber boots", "Hat"],
            "picnic": ["Picnic mat", "Food and snacks", "Trash bag"],
            "travelling": ["ID and tickets", "Phone charger", "Snacks"],
            "outdoor event": ["Chairs or mats", "Phone charger"],
        }
        items.extend(activity_items.get(activity.strip().lower(), []))

        unique = []
        for item in items:               # remove duplicates but keep the order
            if item not in unique:
                unique.append(item)
        return unique