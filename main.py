from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse

from models import ShortenRequest, ShortenResponse, StatsResponse
from storage import Storage
from service import shorten, record_visit

app = FastAPI(title="SnipURL", version="0.1.0")
store = Storage()


@app.post("/shorten", response_model=ShortenResponse)
def create_short_url(req: ShortenRequest):
    if not req.url:
        raise HTTPException(status_code=400, detail="URL must not be empty")
    code = shorten(store, req.url)
    return ShortenResponse(code=code, short_url=f"http://snip.url/{code}")


@app.get("/{code}")
def redirect_to_url(code: str):
    long_url = store.get_url(code)
    if long_url is None:
        raise HTTPException(status_code=404, detail=f"Short code {code!r} not found")
    store.increment_clicks(code)
    record_visit(code)
    return RedirectResponse(long_url)


@app.get("/stats/{code}", response_model=StatsResponse)
def get_stats(code: str):
    long_url = store.get_url(code)
    if long_url is None:
        raise HTTPException(status_code=404, detail=f"Short code {code!r} not found")
    return StatsResponse(
        code=code,
        long_url=long_url,
        clicks=store.get_clicks(code),
    )
