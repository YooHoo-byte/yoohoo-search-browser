from PySide6.QtWebEngineCore import QWebEngineUrlRequestInterceptor
from PySide6.QtCore import QUrl

class AdBlockInterceptor(QWebEngineUrlRequestInterceptor):
    def __init__(self, parent=None):
        super().__init__(parent)
        # Basic blocklist for demonstration (pro browsers use larger lists)
        self.blocklist = [
            "doubleclick.net",
            "google-analytics.com",
            "googlesyndication.com",
            "adservice.google.com",
            "adnxs.com",
            "taboola.com",
            "outbrain.com",
            "scorecardresearch.com",
            "quantserve.com",
            "amazon-adsystem.com"
        ]
        self.enabled = True

    def interceptRequest(self, info):
        if not self.enabled:
            return
            
        url = info.requestUrl().toString()
        for domain in self.blocklist:
            if domain in url:
                info.block(True)
                # print(f"Blocked: {url}")
                return
