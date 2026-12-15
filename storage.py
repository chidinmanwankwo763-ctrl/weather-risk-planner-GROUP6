# Group 6 - Weather Risk & Outdoor Activity Planner
# Name: Jibril Nuru
# LMS ID: NC-NY-000583
# File: storage.py
# Part: StorageManager - save and load search history,
# favourite locations and activity plans (JSON files)

import json
import os
from datetime import datetime

class StorageManager:
    """
    Saves and loads data for the Weather Risk Planner.
    All data is stored as JSON files inside a folder called 'data'.
    Author: Jibril Nuru (NC-NY-000583)
    """

    def __init__(self, data_dir="data"):
        # Folder where all JSON files will be saved
        self.data_dir = data_dir
        # Create the folder if it doesn't exist yet
        os.makedirs(self.data_dir, exist_ok=True)

        # File paths for the 3 things we must store
        self.history_file = os.path.join(self.data_dir, "search_history.json")
        self.favourites_file = os.path.join(self.data_dir, "favourites.json")
        self.plans_file = os.path.join(self.data_dir, "activity_plans.json")

    # ---------- Helper methods (private) ----------

    def _load_json(self, file_path, default):
        """Load a JSON file. If file doesn't exist, return default."""
        if not os.path.exists(file_path):
            return default
        try:
            with open(file_path, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return default

    def _save_json(self, file_path, data):
        """Save data into a JSON file."""
        with open(file_path, "w") as f:
            json.dump(data, f, indent=2)

    # ---------- 1. SEARCH HISTORY ----------

    def save_search(self, location, activity=None):
        """Save a search made by the user."""
        history = self.get_search_history()
        entry = {
            "location": location,
            "activity": activity,
            "date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        history.append(entry)
        self._save_json(self.history_file, history)
        return entry

    def get_search_history(self):
        """Return list of all past searches."""
        return self._load_json(self.history_file, [])

    def clear_search_history(self):
        """Delete all search history."""
        self._save_json(self.history_file, [])
        return True

    # ---------- 2. FAVOURITE LOCATIONS ----------

    def add_favourite(self, location):
        """Add a location to favourites. No duplicates."""
        favourites = self.get_favourites()
        if location not in favourites:
            favourites.append(location)
            self._save_json(self.favourites_file, favourites)
            return True
        return False  # already in favourites

    def remove_favourite(self, location):
        """Remove a location from favourites."""
        favourites = self.get_favourites()
        if location in favourites:
            favourites.remove(location)
            self._save_json(self.favourites_file, favourites)
            return True
        return False

    def get_favourites(self):
        """Return list of favourite locations."""
        return self._load_json(self.favourites_file, [])

    # ---------- 3. ACTIVITY PLANS ----------

    def save_plan(self, location, activity, date, time, risk_level=None):
        """Save an activity plan."""
        plans = self.get_plans()
        plan = {
            "id": len(plans) + 1,  # simple ID
            "location": location,
            "activity": activity,
            "date": date,
            "time": time,
            "risk_level": risk_level,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        plans.append(plan)
        self._save_json(self.plans_file, plans)
        return plan

    def get_plans(self):
        """Return list of all saved activity plans."""
        return self._load_json(self.plans_file, [])

    def delete_plan(self, plan_id):
        """Delete one plan by its ID."""
        plans = self.get_plans()
        new_plans = [p for p in plans if p["id"] != plan_id]
        if len(new_plans) != len(plans):
            self._save_json(self.plans_file, new_plans)
            return True
        return False