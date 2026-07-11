from fastapi import FastAPI

from . import store
from .models import Calendar

# build variant 3
app = FastAPI(title="Calendar service", version="0.1.3")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/calendars")
def search(name: str = ""):
    return store.find_by_name(name)


@app.post("/calendars")
def create(item: Calendar):
    store.add(item.name)
    return item
