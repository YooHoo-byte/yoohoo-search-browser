import os

class StyleManager:
    @staticmethod
    def get_stylesheet(theme_name="monochrome"):
        import sys
        if getattr(sys, 'frozen', False):
            # Running as a bundled executable
            base_path = sys._MEIPASS
            # The structure in MEIPASS will match our relative structure if we bundle it right
            style_dir = os.path.join(base_path, "app", "ui", "styles")
        else:
            style_dir = os.path.dirname(__file__)
            
        qss_path = os.path.join(style_dir, f"{theme_name}.qss")
        
        if not os.path.exists(qss_path):
            return ""
            
        with open(qss_path, "r", encoding="utf-8") as f:
            return f.read()
