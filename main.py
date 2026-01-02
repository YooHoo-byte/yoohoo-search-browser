import sys
import os
from PySide6.QtWidgets import QApplication
from app.ui.main_window import MainWindow
from app.utils.constants import APP_NAME

def main():
    # Set high DPI scaling
    os.environ["QT_AUTO_SCREEN_SCALE_FACTOR"] = "1"
    
    # Workaround for Segmentation Faults on Linux (especially with WebEngine)
    os.environ["QTWEBENGINE_DISABLE_GPU"] = "1"
    # If using Wayland, some WebEngine versions crash; force xcb if needed
    # os.environ["QT_QPA_PLATFORM"] = "xcb" 
    
    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    
    window = MainWindow()
    window.show()
    
    # Initialize first tab
    from app.utils.constants import DEFAULT_URL
    window.add_new_tab(DEFAULT_URL, "Home")
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
