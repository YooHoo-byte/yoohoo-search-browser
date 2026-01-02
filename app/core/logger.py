import logging
import os
from ..utils.constants import BASE_DIR

class Logger:
    @staticmethod
    def get_logger(name="YoohooBrowser"):
        logger = logging.getLogger(name)
        if not logger.handlers:
            logger.setLevel(logging.DEBUG)
            
            # Formatter
            formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
            
            # Console Handler
            ch = logging.StreamHandler()
            ch.setFormatter(formatter)
            logger.addHandler(ch)
            
            # File Handler
            log_path = os.path.join(BASE_DIR, "browser.log")
            fh = logging.FileHandler(log_path)
            fh.setFormatter(formatter)
            logger.addHandler(fh)
            
        return logger
