from .about_dialog import AboutDialog
from .settings_dialog import SettingsDashboard

class DialogManager:
    def __init__(self, parent):
        self.parent = parent

    def show_about(self):
        dialog = AboutDialog(self.parent)
        dialog.exec()

    def show_settings(self):
        dialog = SettingsDashboard(self.parent)
        dialog.exec()
