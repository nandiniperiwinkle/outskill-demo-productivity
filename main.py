from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

from models import ShortenRequest, ShortenResponse, StatsResponse
from storage import Storage
from service import shorten, record_visit, build_short_url

app = FastAPI(title="SnipURL", version="0.1.0")
store = Storage()


def _get_url_or_404(code: str) -> str:
    """Shared lookup: returns the long URL for *code* or raises 404."""
    long_url = store.get_url(code)
    if long_url is None:
        raise HTTPException(status_code=404, detail=f"Code '{code}' not found")
    return long_url


@app.post("/shorten", response_model=ShortenResponse)
def create_short_url(req: ShortenRequest):
    code = shorten(store, req.url)
    return ShortenResponse(code=code, short_url=build_short_url(code))


@app.get("/{code}")
def redirect_to_url(code: str):
    long_url = _get_url_or_404(code)
    store.increment_clicks(code)
    record_visit(code)
    return RedirectResponse(long_url)


@app.get("/stats/{code}", response_model=StatsResponse)
def get_stats(code: str):
    long_url = _get_url_or_404(code)
    return StatsResponse(
        code=code,
        long_url=long_url,
        clicks=store.get_clicks(code),
    )
