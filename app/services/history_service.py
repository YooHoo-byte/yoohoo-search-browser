from ..core.database import DatabaseManager
from datetime import datetime

class HistoryService:
    def __init__(self):
        self.db = DatabaseManager()

    def add_entry(self, url, title):
        if not url or url.startswith("data:"):
            return
        
        query = "INSERT INTO history (url, title, timestamp) VALUES (?, ?, ?)"
        self.db.execute_query(query, (url, title, datetime.now()), commit=True)

    def get_recent(self, limit=100):
        query = "SELECT title, url, timestamp FROM history ORDER BY timestamp DESC LIMIT ?"
        return self.db.execute_query(query, (limit,))

    def search_history(self, term):
        query = "SELECT title, url FROM history WHERE title LIKE ? OR url LIKE ? ORDER BY timestamp DESC"
        pattern = f"%{term}%"
        return self.db.execute_query(query, (pattern, pattern))

    def clear_history(self):
        self.db.execute_query("DELETE FROM history", commit=True)
