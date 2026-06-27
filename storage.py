# In-memory store. Swap for a real database (Redis or Postgres) in production.
class Storage:
    def __init__(self):
        self._urls = {}      # code -> long url
        self._clicks = {}    # code -> click count
        self._counter = 0

    def next_id(self):
        self._counter += 1
        return self._counter

    def save(self, code, long_url):
        self._urls[code] = long_url
        self._clicks[code] = 0

    def code_exists(self, code):
        return code in self._urls

    def get_url(self, code):
        return self._urls.get(code)

    def get_clicks(self, code):
        return self._clicks.get(code, 0)

    def increment_clicks(self, code):
        self._clicks[code] = self.get_clicks(code) + 1
        return self._clicks[code]

    def get_entry(self, code):
        """Return (url, clicks) for a code, or None if missing."""
        if not self.code_exists(code):
            return None
        return self.get_url(code), self.get_clicks(code)
