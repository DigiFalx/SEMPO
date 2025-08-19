from fastapi import FastAPI
from pydantic import BaseModel
from services.openai_service import generate_caption, generate_content_calendar
from services.exporter import export_calendar_to_csv, export_calendar_to_ics

app = FastAPI()

class CaptionRequest(BaseModel):
    brand: str
    topic: str
    platform: str = "instagram"

@app.post("/ai/caption")
def ai_caption(req: CaptionRequest):
    return {"captions": generate_caption(req.brand, req.topic, req.platform)}

class CalendarRequest(BaseModel):
    brand: str
    niche: str
    days: int = 30

@app.post("/ai/calendar")
def ai_calendar(req: CalendarRequest):
    return {"calendar": generate_content_calendar(req.brand, req.niche, req.days)}

@app.post("/ai/export/csv")
def export_csv(req: CalendarRequest):
    cal = generate_content_calendar(req.brand, req.niche, req.days)
    export_calendar_to_csv(cal, "calendar.csv")
    return {"file": "calendar.csv created"}

@app.post("/ai/export/ics")
def export_ics(req: CalendarRequest):
    cal = generate_content_calendar(req.brand, req.niche, req.days)
    export_calendar_to_ics(cal, "calendar.ics")
    return {"file": "calendar.ics created"}
