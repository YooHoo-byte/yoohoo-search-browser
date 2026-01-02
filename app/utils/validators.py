import re

class RequestValidator:
    @staticmethod
    def is_search_query(text):
        if not text: return False
        # If it contains spaces or doesn't look like a domain, it's a search
        if " " in text.strip(): return True
        # Basic domain check
        return not bool(re.match(r'^(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}$', text))

    @staticmethod
    def clean_url(url):
        url = url.strip()
        if not url.startswith(("http://", "https://", "file://")):
            return "https://" + url
        return url
