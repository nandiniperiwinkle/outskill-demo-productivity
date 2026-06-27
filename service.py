import string

ALPHABET = string.ascii_lowercase + string.ascii_uppercase + string.digits  # 62 characters


def encode_base62(num):
    if num < 0:
        raise ValueError(f"encode_base62 requires a non-negative integer, got {num}")
    if num == 0:
        return ALPHABET[0]
    out = ""
    while num > 0:
        out = ALPHABET[num % 62] + out
        num //= 62
    return out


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
