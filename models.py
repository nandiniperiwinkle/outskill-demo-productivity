import re

from pydantic import BaseModel, field_validator

_URL_RE = re.compile(
    r"^https?://"           # scheme
    r"[^\s/$.?#][^\s]*$",   # minimal authority + path
    re.IGNORECASE,
)


class ShortenRequest(BaseModel):
    url: str

    @field_validator("url")
    @classmethod
    def validate_url(cls, v: str) -> str:
        if not _URL_RE.match(v):
            raise ValueError("Only http and https URLs are accepted")
        return v


class ShortenResponse(BaseModel):
    code: str
    short_url: str


class StatsResponse(BaseModel):
    code: str
    long_url: str
    clicks: int
