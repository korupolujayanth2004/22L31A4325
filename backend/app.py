from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import RedirectResponse, JSONResponse
from .models import CreateUrl, UrlResponse, UrlStats
from .db import Storage
from login_middlewares.logger import Log


import os
from datetime import datetime

app = FastAPI()
store = Storage()
TOKEN = os.environ.get("BEARER_TOKEN", "your_token_here")
BASE = "http://localhost:8000"

async def log(level, package, message):
    await Log("backend", level, package, message, TOKEN)

@app.post("/shorturls", response_model=UrlResponse, status_code=201)
async def create_shorturl(data: CreateUrl):
    try:
        sc = data.shortcode
        if sc and not sc.isalnum():
            await log("error", "controller", "Shortcode must be alphanumeric")
            raise HTTPException(422, "Shortcode invalid")
        saved = store.save_url(data.url, data.validity, sc)
        if saved is None:
            await log("error", "controller", f"Shortcode {sc} exists")
            raise HTTPException(409, "Shortcode taken")
        code, expiry = saved
        await log("info", "controller", f"Short URL created: {code}")
        return UrlResponse(shortLink=f"{BASE}/{code}", expiry=expiry.isoformat()+"Z")
    except Exception as e:
        await log("fatal", "controller", f"Error create_shorturl: {str(e)}")
        raise

@app.get("/{code}")
async def redirect_shorturl(code: str, request: Request):
    url_data = store.get_url(code)
    if not url_data:
        await log("warn", "controller", f"Redirect fail: {code} no exist")
        raise HTTPException(404, "Shortcode not found")
    if datetime.utcnow() > url_data["expiry"]:
        await log("warn", "controller", f"Redirect fail: {code} expired")
        raise HTTPException(410, "Shortcode expired")
    ref = request.headers.get("referer")
    geo = request.client.host
    store.record_click(code, ref, geo)
    await log("info", "controller", f"Redirected {code}")
    return RedirectResponse(url=url_data["url"])

@app.get("/shorturls/{code}", response_model=UrlStats)
async def get_stats(code: str):
    stats = store.get_stats(code)
    if stats is None:
        await log("error", "controller", f"Stats fail: {code} no exist")
        raise HTTPException(404, "Shortcode not found")
    await log("info", "controller", f"Stats retrieved {code}")
    return stats

@app.exception_handler(HTTPException)
async def handler(request, exc):
    await log("error", "controller", f"HTTPException {exc.detail}")
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.detail})

@app.exception_handler(Exception)
async def generic_handler(request, exc):
    await log("fatal", "controller", f"Unhandled exception: {str(exc)}")
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})
