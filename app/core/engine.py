from PySide6.QtWebEngineWidgets import QWebEngineView
from PySide6.QtCore import QUrl, Signal

class BrowserEngine(QWebEngineView):
    # Signals for higher-level UI updates
    url_changed = Signal(QUrl)
    title_changed = Signal(str)
    load_progress = Signal(int)
    load_started = Signal()
    load_finished = Signal(bool)
    download_requested = Signal(object) # Passes QWebEngineDownloadRequest

    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_features()
        self._apply_agent_settings()
        self._setup_connections()

    def _init_features(self):
        # Ad Blocker
        from .interceptor import AdBlockInterceptor
        from ..services.settings_service import SettingsService
        
        self.interceptor = AdBlockInterceptor(self)
        self.interceptor.enabled = SettingsService().get_bool("block_ads", True)
        self.page().profile().setUrlRequestInterceptor(self.interceptor)
        
        # Downloads
        self.page().profile().downloadRequested.connect(self.download_requested.emit)

    def _apply_agent_settings(self):
        from ..services.settings_service import SettingsService
        ua = SettingsService().get_string("user_agent", "Default")
        
        agents = {
            "Chrome/Windows": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
            "Safari/Mac": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15",
            "Firefox/Linux": "Mozilla/5.0 (X11; Linux x86_64; rv:109.0) Gecko/20100101 Firefox/119.0"
        }
        
        if ua in agents:
            self.page().setHttpUserAgent(agents[ua])

    def _setup_connections(self):
        self.urlChanged.connect(self.url_changed.emit)
        self.titleChanged.connect(self.title_changed.emit)
        self.loadStarted.connect(self.load_started.emit)
        self.loadProgress.connect(self.load_progress.emit)
        self.loadFinished.connect(self.load_finished.emit)

    def navigate(self, url_str):
        if not url_str:
            return
            
        if "." not in url_str or " " in url_str:
            # Handle search
            from ..utils.constants import SEARCH_URL
            url = QUrl(SEARCH_URL + url_str.replace(" ", "+"))
        elif not url_str.startswith(("http://", "https://", "file://")):
            url = QUrl("https://" + url_str)
        else:
            url = QUrl(url_str)
            
        self.setUrl(url)
