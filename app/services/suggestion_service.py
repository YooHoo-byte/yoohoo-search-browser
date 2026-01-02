from .history_service import HistoryService
from .bookmark_service import BookmarkService

class SuggestionService:
    def __init__(self):
        self.history = HistoryService()
        self.bookmarks = BookmarkService()

    def get_suggestions(self, limit=200):
        # Fetch history and bookmarks
        hist = self.history.get_recent(limit)
        bks = self.bookmarks.get_all()
        
        # Merge and unique
        urls = set()
        for item in hist: urls.add(item[1])
        for item in bks: urls.add(item[1])
        
        return list(urls)
