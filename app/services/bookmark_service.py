from ..core.database import DatabaseManager

class BookmarkService:
    def __init__(self):
        self.db = DatabaseManager()

    def add_bookmark(self, url, title, category="Uncategorized"):
        # Check if already bookmarked
        existing = self.db.execute_query("SELECT id FROM bookmarks WHERE url = ?", (url,))
        if existing:
            return False
            
        query = "INSERT INTO bookmarks (url, title, category) VALUES (?, ?, ?)"
        self.db.execute_query(query, (url, title, category), commit=True)
        return True

    def remove_bookmark(self, url):
        self.db.execute_query("DELETE FROM bookmarks WHERE url = ?", (url,), commit=True)

    def get_all(self):
        return self.db.execute_query("SELECT title, url, category FROM bookmarks ORDER BY category, title")

    def is_bookmarked(self, url):
        return bool(self.db.execute_query("SELECT id FROM bookmarks WHERE url = ?", (url,)))
