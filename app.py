from fastapi import FastAPI
from fastapi.responses import RedirectResponse

from youtube import get_stream_url

app = FastAPI(title="YouTube News")

@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/play")
def play(id: str):
    url = get_stream_url(id)
    return RedirectResponse(url=url, status_code=302)
