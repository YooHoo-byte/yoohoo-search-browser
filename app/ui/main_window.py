from PySide6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QDockWidget, QStatusBar, QProgressBar, QSizePolicy
from PySide6.QtCore import Qt, QUrl, QTimer, QEvent
from PySide6.QtGui import QAction, QShortcut, QKeySequence
from .toolbar import NavigationToolBar
from .address_bar import AddressBar
from .tabs.tab_manager import TabWidget
from .sidebar.activity_panel import ActivitySidebar
from .styles.style_manager import StyleManager
from .dialogs.dialog_manager import DialogManager
from ..services.bookmark_service import BookmarkService
from ..services.settings_service import SettingsService
from ..utils.constants import APP_NAME, DEFAULT_URL, SIDEBAR_WIDTH
from ..utils.icons import IconConfig
from .downloads import DownloadsPanel

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(APP_NAME)
        self.resize(1400, 900)
        
        self.bookmark_service = BookmarkService()
        self.settings_service = SettingsService()
        self.dialog_manager = DialogManager(self)
        
        self._init_ui()
        self._setup_downloads()
        self._apply_styles()
        self._setup_connections()

    def _setup_downloads(self):
        # We also need to handle downloads that aren't tied to a specific tab browse session
        # though QWebEngineProfile handles this globally if connected.
        pass

    def _init_ui(self):
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)
        
        self.toolbar = NavigationToolBar(self)
        self.addToolBar(self.toolbar)
        
        # Spacer for centering
        left_spacer = QWidget()
        left_spacer.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding) # Expanding
        self.toolbar.addWidget(left_spacer)
        
        self.address_bar = AddressBar()
        self.address_bar.setMinimumWidth(600)
        self.toolbar.addWidget(self.address_bar)
        
        right_spacer = QWidget()
        right_spacer.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding) # Expanding
        self.toolbar.addWidget(right_spacer)
        
        # Action Buttons
        self.bookmark_btn = self.toolbar._create_btn(IconConfig.BOOKMARK, "Bookmark this Page")
        self.toolbar.addWidget(self.bookmark_btn)
        
        self.new_tab_btn = self.toolbar._create_btn(IconConfig.PLUS, "New Tab")
        self.toolbar.addWidget(self.new_tab_btn)
        
        self.downloads_btn = self.toolbar._create_btn(IconConfig.DOWNLOADS, "Downloads")
        self.toolbar.addWidget(self.downloads_btn)

        self.sidebar_btn = self.toolbar._create_btn(IconConfig.MENU, "Activity")
        self.toolbar.addWidget(self.sidebar_btn)
        
        # Navigation via shortcuts/menu only for these to keep toolbar clean
        # (Already hooked in DialogManager if needed)
        
        self.tabs = TabWidget(self)
        self.main_layout.addWidget(self.tabs)
        
        self.sidebar = QDockWidget("Activity", self)
        self.activity_panel = ActivitySidebar()
        self.sidebar.setWidget(self.activity_panel)
        self.addDockWidget(Qt.LeftDockWidgetArea, self.sidebar)
        self.sidebar.hide()

        # Downloads Panel (Right)
        self.downloads_sidebar = QDockWidget("Downloads", self)
        self.downloads_panel = DownloadsPanel()
        self.downloads_sidebar.setWidget(self.downloads_panel)
        self.addDockWidget(Qt.RightDockWidgetArea, self.downloads_sidebar)
        self.downloads_sidebar.hide()
        
        # Laser Progress Bar (Thin line at top of content area)
        self.progress_bar = QProgressBar()
        self.progress_bar.setMaximumHeight(2)
        self.progress_bar.setTextVisible(False)
        self.progress_bar.setStyleSheet("background: transparent; border: none;")
        self.main_layout.insertWidget(1, self.progress_bar)
        self.progress_bar.hide()
        
        # Status Bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

    def _apply_styles(self):
        self.setStyleSheet(StyleManager.get_stylesheet("monochrome"))

    def _setup_connections(self):
        self.new_tab_btn.clicked.connect(lambda: self.add_new_tab())
        self.sidebar_btn.clicked.connect(self.toggle_sidebar)
        self.downloads_btn.clicked.connect(self.toggle_downloads)
        self.bookmark_btn.clicked.connect(self._toggle_bookmark)
        self.activity_panel.link_clicked.connect(self.add_new_tab)
        
        # Main Menu
        from PySide6.QtWidgets import QMenu
        self.main_menu = QMenu(self)
        self.main_menu.addAction("Settings", self.dialog_manager.show_settings)
        self.main_menu.addAction("Downloads", self.toggle_downloads)
        self.main_menu.addAction("About", self.dialog_manager.show_about)
        self.main_menu.addSeparator()
        self.main_menu.addAction("Exit", self.close)
        
        self.sidebar_btn.setMenu(self.main_menu)
        
        self.toolbar.back_btn.clicked.connect(lambda: self.tabs.current_browser().back())
        self.toolbar.forward_btn.clicked.connect(lambda: self.tabs.current_browser().forward())
        self.toolbar.reload_btn.clicked.connect(lambda: self.tabs.current_browser().reload())
        self.toolbar.home_btn.clicked.connect(self._go_home)
        
        self.address_bar.returnPressed.connect(self._on_address_entered)
        self.tabs.currentChanged.connect(self._on_tab_changed)
        
        # Shortcuts
        self.dev_tools_shortcut = QShortcut(QKeySequence("F12"), self)
        self.dev_tools_shortcut.activated.connect(self._toggle_dev_tools)
        
        self.inspect_shortcut = QShortcut(QKeySequence("Ctrl+Shift+I"), self)
        self.inspect_shortcut.activated.connect(self._toggle_dev_tools)

    def add_new_tab(self, url=DEFAULT_URL, label="New Tab"):
        browser = self.tabs.add_new_tab(url, label)
        browser.url_changed.connect(lambda q: self._on_browser_url_changed(q, browser))
        browser.load_started.connect(lambda: self._on_load_started(browser))
        browser.load_progress.connect(lambda p: self._on_load_progress(browser, p))
        browser.load_finished.connect(lambda s: self._on_load_finished(browser, s))
        browser.download_requested.connect(self._on_download_requested)
        self.address_bar.refresh_suggestions()

    def _on_browser_url_changed(self, qurl, browser):
        if browser == self.tabs.current_browser():
            self.address_bar.setText(qurl.toString())
            self._update_bookmark_icon(qurl.toString())

    def _on_load_started(self, browser):
        if browser == self.tabs.current_browser():
            self.progress_bar.show()
            self.progress_bar.setValue(0)

    def _on_load_progress(self, browser, p):
        if browser == self.tabs.current_browser():
            self.progress_bar.setValue(p)

    def _on_load_finished(self, browser, success):
        if browser == self.tabs.current_browser():
            self.progress_bar.hide()
        
        if success and self.settings_service.get_bool("save_history", True):
            from ..services.history_service import HistoryService
            HistoryService().add_entry(browser.url().toString(), browser.title())

    def _on_address_entered(self):
        self.tabs.current_browser().navigate(self.address_bar.text())
        self.address_bar.refresh_suggestions()

    def _on_tab_changed(self, index):
        if index != -1:
            url = self.tabs.current_browser().url().toString()
            self.address_bar.setText(url)
            self._update_bookmark_icon(url)

    def _toggle_bookmark(self):
        browser = self.tabs.current_browser()
        url = browser.url().toString()
        if self.bookmark_service.is_bookmarked(url):
            self.bookmark_service.remove_bookmark(url)
        else:
            self.bookmark_service.add_bookmark(url, browser.title())
        self._update_bookmark_icon(url)
        self.address_bar.refresh_suggestions()

    def _update_bookmark_icon(self, url):
        if self.bookmark_service.is_bookmarked(url):
            self.bookmark_btn.setStyleSheet("color: #ffd700; border-color: #ffd700;")
        else:
            self.bookmark_btn.setStyleSheet("")

    def toggle_sidebar(self):
        if self.sidebar.isVisible():
            self.sidebar.hide()
        else:
            self.activity_panel.refresh()
            self.sidebar.show()

    def toggle_downloads(self):
        if self.downloads_sidebar.isVisible():
            self.downloads_sidebar.hide()
        else:
            self.downloads_sidebar.show()

    def _on_download_requested(self, download):
        self.downloads_panel.add_download(download)
        self.downloads_sidebar.show()

    def _go_home(self):
        home = self.settings_service.get_string("home_page", DEFAULT_URL)
        self.tabs.current_browser().navigate(home)

    def _toggle_dev_tools(self):
        browser = self.tabs.current_browser()
        if browser:
            from PySide6.QtWebEngineCore import QWebEnginePage
            # Create a dedicated DevTools window
            if not hasattr(self, 'dev_tools_window'):
                from PySide6.QtWebEngineWidgets import QWebEngineView
                self.dev_tools_window = QMainWindow(self)
                self.dev_tools_window.setWindowTitle("Developer Tools")
                self.dev_tools_window.resize(1000, 700)
                self.dev_tools_view = QWebEngineView()
                self.dev_tools_window.setCentralWidget(self.dev_tools_view)
            
            browser.page().setDevToolsPage(self.dev_tools_view.page())
            self.dev_tools_window.show()
            self.dev_tools_window.raise_()

    def closeEvent(self, event):
        if self.settings_service.get_bool("privacy_guard", False):
            from ..core.database import DatabaseManager
            db = DatabaseManager()
            db.execute_query("DELETE FROM history", commit=True)
        super().closeEvent(event)
