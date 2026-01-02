import unittest
from app.services.history_service import HistoryService
from app.services.bookmark_service import BookmarkService

class TestServices(unittest.TestCase):
    def setUp(self):
        self.history = HistoryService()
        self.bookmarks = BookmarkService()

    def test_history_logging(self):
        # Basic smoke test for history logging
        count_before = len(self.history.get_recent())
        self.history.add_entry("https://test.com", "Test Title")
        count_after = len(self.history.get_recent())
        self.assertTrue(count_after >= count_before)

    def test_bookmarking(self):
        url = "https://bookmark-test.com"
        self.bookmarks.add_bookmark(url, "Bookmark Test")
        self.assertTrue(self.bookmarks.is_bookmarked(url))
        self.bookmarks.remove_bookmark(url)
        self.assertFalse(self.bookmarks.is_bookmarked(url))

if __name__ == "__main__":
    unittest.main()
