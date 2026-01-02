from PySide6.QtWidgets import QWidget, QVBoxLayout, QListWidget, QListWidgetItem, QLabel
from PySide6.QtCore import Qt, Signal
from ...services.history_service import HistoryService
from ...services.bookmark_service import BookmarkService

class ActivitySidebar(QWidget):
    link_clicked = Signal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.history_service = HistoryService()
        self.bookmark_service = BookmarkService()
        self._init_ui()

    def _init_ui(self):
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        # Section Label
        self.label = QLabel("Recent Activity")
        self.label.setAlignment(Qt.AlignCenter)
        self.label.setStyleSheet("padding: 10px; font-weight: bold; color: #ffffff;")
        self.layout.addWidget(self.label)
        
        # List
        self.list_widget = QListWidget()
        self.list_widget.itemDoubleClicked.connect(self._on_item_clicked)
        self.layout.addWidget(self.list_widget)

    def refresh(self):
        self.list_widget.clear()
        history = self.history_service.get_recent(50)
        for title, url, _ in history:
            item = QListWidgetItem(f"{title}\n{url}")
            item.setData(Qt.UserRole, url)
            self.list_widget.addItem(item)

    def _on_item_clicked(self, item):
        url = item.data(Qt.UserRole)
        self.link_clicked.emit(url)
