from PySide6.QtWidgets import QLineEdit, QCompleter
from PySide6.QtCore import Qt, QStringListModel
from ..services.suggestion_service import SuggestionService

class AddressBar(QLineEdit):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setPlaceholderText("Search or enter address...")
        self.suggestion_service = SuggestionService()
        self._setup_completer()

    def _setup_completer(self):
        self.completer_obj = QCompleter([])
        self.completer_obj.setCaseSensitivity(Qt.CaseInsensitive)
        self.completer_obj.setFilterMode(Qt.MatchContains)
        self.setCompleter(self.completer_obj)
        self.refresh_suggestions()

    def refresh_suggestions(self):
        # Fetch converged suggestions from the service
        suggestions = self.suggestion_service.get_suggestions()
        
        model = QStringListModel(suggestions)
        self.completer_obj.setModel(model)
