import json
from ..core.database import DatabaseManager

class SettingsService:
    def __init__(self):
        self.db = DatabaseManager()

    def set_value(self, key, value):
        query = "INSERT OR REPLACE INTO settings (key, value) VALUES (?, ?)"
        self.db.execute_query(query, (key, str(value)), commit=True)

    def get_value(self, key, default=None):
        query = "SELECT value FROM settings WHERE key = ?"
        result = self.db.execute_query(query, (key,))
        if result:
            return result[0][0]
        return default

    def set_bool(self, key, value):
        self.set_value(key, "1" if value else "0")

    def get_bool(self, key, default=False):
        val = self.get_value(key)
        if val is None:
            return default
        return val == "1"

    def set_int(self, key, value):
        self.set_value(key, str(value))

    def get_int(self, key, default=0):
        try:
            return int(self.get_value(key, default))
        except (ValueError, TypeError):
            return default

    def get_string(self, key, default=""):
        return self.get_value(key, default)
