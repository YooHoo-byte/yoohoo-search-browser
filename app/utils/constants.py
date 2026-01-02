import os

# Paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DB_PATH = os.path.join(BASE_DIR, "browser.db")
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
ICONS_DIR = os.path.join(ASSETS_DIR, "icons")

APP_NAME = "Yoohoo Browser Pro"
VERSION = "2.0.0"
# Use three slashes for absolute paths on Linux: file:///path/to/file
DEFAULT_URL = f"file://{os.path.join(BASE_DIR, 'assets', 'new_tab.html')}"
SEARCH_URL = "https://yoohoo-search.web.app/search?q="

# UI Settings
TAB_MIN_WIDTH = 120
TOOL_BUTTON_SIZE = 40
SIDEBAR_WIDTH = 300
