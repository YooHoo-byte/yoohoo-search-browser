from PySide6.QtWidgets import (QDialog, QVBoxLayout, QHBoxLayout, QWidget, 
                             QLabel, QPushButton, QStackedWidget, QCheckBox, 
                             QLineEdit, QComboBox, QScrollArea, QFrame)
from PySide6.QtCore import Qt, QSize
from ...services.settings_service import SettingsService
from ...utils.constants import DEFAULT_URL

class DashboardTab(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setCheckable(True)
        self.setFixedWidth(180)
        self.setFixedHeight(50)
        self.setCursor(Qt.PointingHandCursor)

class SettingsDashboard(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Yoohoo Browser Pro Settings")
        self.setFixedSize(900, 650)
        self.settings = SettingsService()
        self._init_ui()
        self._load_settings()

    def accept(self):
        # Save on close
        self.settings.set_value("home_page", self.home_page_input.text())
        self.settings.set_bool("save_history", self.history_check.isChecked())
        self.settings.set_bool("privacy_guard", self.auto_clear_check.isChecked())
        self.settings.set_value("user_agent", self.ua_spoof_combo.currentText())
        super().accept()

    def _init_ui(self):
        self.main_layout = QVBoxLayout(self)
        self.main_layout.setContentsMargins(0, 0, 0, 0)
        self.main_layout.setSpacing(0)

        # Body (Nav + Content)
        self.body_container = QWidget()
        self.body_layout = QHBoxLayout(self.body_container)
        self.body_layout.setContentsMargins(0, 0, 0, 0)
        self.body_layout.setSpacing(0)

        # Sidebar Navigation
        self.nav_panel = QFrame()
        self.nav_panel.setObjectName("dashboard-nav")
        self.nav_panel.setFixedWidth(220)
        self.nav_layout = QVBoxLayout(self.nav_panel)
        self.nav_layout.setContentsMargins(10, 30, 10, 30)
        self.nav_layout.setSpacing(10)

        nav_title = QLabel("SETTINGS")
        nav_title.setStyleSheet("font-size: 11px; font-weight: bold; letter-spacing: 2px; margin-bottom: 20px; color: #555;")
        self.nav_layout.addWidget(nav_title, 0, Qt.AlignCenter)

        self.btn_general = DashboardTab("General")
        self.btn_appearance = DashboardTab("Appearance")
        self.btn_privacy = DashboardTab("Privacy")
        self.btn_advanced = DashboardTab("Development")

        self.nav_btns = [self.btn_general, self.btn_appearance, self.btn_privacy, self.btn_advanced]
        for i, btn in enumerate(self.nav_btns):
            self.nav_layout.addWidget(btn)
            btn.clicked.connect(lambda checked, idx=i: self._switch_tab(idx))

        self.nav_layout.addStretch()
        self.body_layout.addWidget(self.nav_panel)

        # Content Area
        self.content_stack = QStackedWidget()
        self.content_stack.setObjectName("dashboard-content")
        self.body_layout.addWidget(self.content_stack)
        
        self.main_layout.addWidget(self.body_container)

        # Footer
        self.footer = QFrame()
        self.footer.setFixedHeight(70)
        self.footer.setStyleSheet("background: #0a0a0a; border-top: 1px solid #1a1a1a;")
        self.footer_layout = QHBoxLayout(self.footer)
        self.footer_layout.addStretch()
        
        self.done_btn = QPushButton("Done")
        self.done_btn.setFixedSize(100, 36)
        self.done_btn.setObjectName("action-btn")
        self.done_btn.clicked.connect(self.accept)
        self.footer_layout.addWidget(self.done_btn)
        
        self.main_layout.addWidget(self.footer)

        self._setup_tabs()
        self._switch_tab(0)

    def _setup_tabs(self):
        # Tab 1: General
        self.tab_general = self._create_scroll_tab()
        gen_layout = self.tab_general.widget().layout()
        
        self.home_page_input = self._add_input(gen_layout, "Home Page URL", "URL to load on startup")
        self.search_engine_combo = self._add_combo(gen_layout, "Search Engine", ["Yoohoo (Default)", "Google", "Bing"])
        self.history_check = self._add_check(gen_layout, "Save Browsing History", "Keep record of visited sites")
        
        self.content_stack.addWidget(self.tab_general)

        # Tab 2: Appearance
        self.tab_appearance = self._create_scroll_tab()
        app_layout = self.tab_appearance.widget().layout()
        
        self.ui_scale_combo = self._add_combo(app_layout, "Interface Scale", ["100%", "125%", "150%"])
        self.accent_color_combo = self._add_combo(app_layout, "Accent Color", ["White (Pure)", "Silver", "Gray"])
        self.show_bookmarks_bar = self._add_check(app_layout, "Show Bookmarks Bar", "Quick access to your favorites")
        
        self.content_stack.addWidget(self.tab_appearance)

        # Tab 3: Privacy
        self.tab_privacy = self._create_scroll_tab()
        priv_layout = self.tab_privacy.widget().layout()
        
        self.auto_clear_check = self._add_check(priv_layout, "Privacy Guard", "Auto-clear history on exit")
        self.block_scripts_check = self._add_check(priv_layout, "Block Ad Scripts", "Prevent aggressive trackers")
        self.ua_spoof_combo = self._add_combo(priv_layout, "User-Agent", ["Default", "Chrome/Windows", "Safari/Mac", "Firefox/Linux"])
        
        self.content_stack.addWidget(self.tab_privacy)

        # Tab 4: Advanced
        self.tab_advanced = self._create_scroll_tab()
        adv_layout = self.tab_advanced.widget().layout()
        adv_layout.addWidget(QLabel("Advanced developer tools and laboratory features."))
        
        self.content_stack.addWidget(self.tab_advanced)

    def _create_scroll_tab(self):
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(25)
        layout.addStretch()
        scroll.setWidget(container)
        return scroll

    def _add_input(self, layout, label, placeholder):
        layout.addWidget(QLabel(f"<b>{label}</b>"))
        inp = QLineEdit()
        inp.setPlaceholderText(placeholder)
        layout.addWidget(inp)
        return inp

    def _add_check(self, layout, label, desc):
        chk = QCheckBox(label)
        chk.setStyleSheet("margin-top: 10px;")
        layout.addWidget(chk)
        if desc:
            lbl = QLabel(desc)
            lbl.setStyleSheet("color: #666; font-size: 12px; margin-left: 25px;")
            layout.addWidget(lbl)
        return chk

    def _add_combo(self, layout, label, items):
        layout.addWidget(QLabel(f"<b>{label}</b>"))
        cmb = QComboBox()
        cmb.addItems(items)
        layout.addWidget(cmb)
        return cmb

    def _switch_tab(self, index):
        for i, btn in enumerate(self.nav_btns):
            btn.setChecked(i == index)
        self.content_stack.setCurrentIndex(index)

    def _load_settings(self):
        self.home_page_input.setText(self.settings.get_string("home_page", DEFAULT_URL))
        self.history_check.setChecked(self.settings.get_bool("save_history", True))
        self.auto_clear_check.setChecked(self.settings.get_bool("privacy_guard", False))
        self.ua_spoof_combo.setCurrentText(self.settings.get_string("user_agent", "Default"))

    def accept(self):
        # Save on close
        self.settings.set_value("home_page", self.home_page_input.text())
        self.settings.set_bool("save_history", self.history_check.isChecked())
        self.settings.set_bool("privacy_guard", self.auto_clear_check.isChecked())
        self.settings.set_value("user_agent", self.ua_spoof_combo.currentText())
        super().accept()
