import string

ALPHABET = (
    string.ascii_lowercase + string.ascii_uppercase + string.digits
)
SHORT_URL_BASE = "http://snip.url"


def encode_base62(num):
    if num == 0:
        return ALPHABET[0]
    out = ""
    while num > 0:
        out = ALPHABET[num % 62] + out
        num //= 62
    return out


def build_short_url(code):
    return f"{SHORT_URL_BASE}/{code}"


def record_visit(code, log=None):
    if log is None:
        log = []
    log.append(code)
    return log


def shorten(storage, long_url):
    new_id = storage.next_id()
    code = encode_base62(new_id)
    storage.save(code, long_url)
    return code
