from PySide6.QtWidgets import QTabWidget, QWidget, QVBoxLayout
from PySide6.QtCore import Signal
from ...core.engine import BrowserEngine

class TabWidget(QTabWidget):
    tab_changed = Signal(int)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setTabsClosable(True)
        self.setMovable(True)
        self.setDocumentMode(True)
        self.tabCloseRequested.connect(self.close_tab)

    def add_new_tab(self, url, label="New Tab"):
        browser = BrowserEngine()
        browser.navigate(url)
        
        index = self.addTab(browser, label)
        self.setCurrentIndex(index)
        
        # Connect browser signals to tab updates
        browser.title_changed.connect(lambda title: self.setTabText(self.indexOf(browser), title[:20]))
        return browser

    def close_tab(self, index):
        if self.count() > 1:
            widget = self.widget(index)
            self.removeTab(index)
            widget.deleteLater()
        else:
            # Reset the last tab instead of closing
            from ...utils.constants import DEFAULT_URL
            self.currentWidget().navigate(DEFAULT_URL)

    def current_browser(self) -> BrowserEngine:
        return self.currentWidget()
