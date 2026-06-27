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

    def get_url(self, code):
        return self._urls.get(code)

    def increment_clicks(self, code):
        if code not in self._clicks:
            raise KeyError(f"Unknown short code: {code!r}")
        self._clicks[code] = self._clicks[code] + 1
        return self._clicks[code]

    def get_clicks(self, code):
        return self._clicks.get(code, 0)
