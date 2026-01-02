from PySide6.QtWidgets import (QWidget, QVBoxLayout, QListWidget, QListWidgetItem, 
                             QLabel, QProgressBar, QHBoxLayout, QPushButton)
from PySide6.QtCore import Qt, Signal, QFileInfo
import os

class DownloadItemWidget(QWidget):
    removed = Signal()

    def __init__(self, download_item, parent=None):
        super().__init__(parent)
        self.item = download_item
        self._init_ui()
        self._setup_connections()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 5, 10, 5)
        
        # Meta info layer
        meta_layout = QHBoxLayout()
        filename = QFileInfo(self.item.downloadDirectory() + "/" + self.item.downloadFileName()).fileName()
        self.name_label = QLabel(filename)
        self.name_label.setStyleSheet("font-weight: bold; color: #ffffff;")
        meta_layout.addWidget(self.name_label)
        
        self.status_label = QLabel("Starting...")
        self.status_label.setStyleSheet("font-size: 11px; color: #888;")
        meta_layout.addStretch()
        meta_layout.addWidget(self.status_label)
        
        layout.addLayout(meta_layout)
        
        # Progress layer
        self.progress = QProgressBar()
        self.progress.setFixedHeight(4)
        self.progress.setTextVisible(False)
        self.progress.setStyleSheet("""
            QProgressBar { background: #2c2c2e; border: none; border-radius: 2px; }
            QProgressBar::chunk { background: #0071e3; border-radius: 2px; }
        """)
        layout.addWidget(self.progress)

    def _setup_connections(self):
        self.item.receivedBytesChanged.connect(self._update_progress)
        self.item.stateChanged.connect(self._on_state_changed)

    def _update_progress(self):
        received = self.item.receivedBytes()
        total = self.item.totalBytes()
        if total > 0:
            pc = int((received / total) * 100)
            self.progress.setValue(pc)
            self.status_label.setText(f"{pc}%")
        else:
            self.status_label.setText(f"{received / 1024:.1f} KB")

    def _on_state_changed(self, state):
        from PySide6.QtWebEngineCore import QWebEngineDownloadRequest
        if state == QWebEngineDownloadRequest.DownloadCompleted:
            self.status_label.setText("Completed")
            self.status_label.setStyleSheet("color: #34c759; font-size: 11px;")
        elif state == QWebEngineDownloadRequest.DownloadCancelled:
            self.status_label.setText("Cancelled")
            self.status_label.setStyleSheet("color: #ff3b30; font-size: 11px;")
        elif state == QWebEngineDownloadRequest.DownloadInterrupted:
            self.status_label.setText("Interrupted")

class DownloadsPanel(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        
        header = QLabel("Downloads")
        header.setAlignment(Qt.AlignCenter)
        header.setStyleSheet("padding: 10px; font-weight: bold; font-size: 14px; border-bottom: 1px solid #333;")
        layout.addWidget(header)
        
        self.list_widget = QListWidget()
        self.list_widget.setStyleSheet("background: transparent; border: none;")
        self.list_widget.setSpacing(5)
        layout.addWidget(self.list_widget)

    def add_download(self, download_item):
        item = QListWidgetItem(self.list_widget)
        widget = DownloadItemWidget(download_item)
        item.setSizeHint(widget.sizeHint())
        self.list_widget.addItem(item)
        self.list_widget.setItemWidget(item, widget)
        
        # Start the download
        # Default to Downloads folder
        download_path = os.path.join(os.path.expanduser("~"), "Downloads")
        if not os.path.exists(download_path):
            download_path = os.getcwd()
            
        download_item.setDownloadDirectory(download_path)
        download_item.accept()
