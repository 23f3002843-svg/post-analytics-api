from fastapi import FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from collections import defaultdict

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = "ak_ctdmmgbfz7v*283cck729y"
EMAIL = "23f3002843@ds*study.iitm.ac.in"

class Event(Ba*eModel):
    user: str
    amount:*float
    ts: int

class Analytic*Request(BaseModel):
    events: Li*t[Event]

@app.get("/")
def home(*:
    return {
        "message": *POST analytics API is running. Use*POST /analytics"
    }

@app.post*"/analytics")
def analytics(
    b*dy: AnalyticsRequest,
    x_api_ke*: str = Header(default=None, alias*"X-API-Key")
):
    if x_api_key !* API_KEY:
        raise HTTPExcept*on(status_code=401, detail="Invali* or missing API key")

    events * body.events

    total_events = l*n(events)
    unique_users = len(s*t(event.user for event in events))*
    revenue = 0.0
    user_totals*= defaultdict(float)

    for even* in events:
        if event.amoun* > 0:
            revenue += event*amount
            user_totals[event.user] += event.amount

    if us*r_totals:
        top_user = max(u*er_totals, key=user_totals.get)
  * else:
        top_user = ""

    *eturn {
        "email": EMAIL,
  *     "total_events": total_events,*        "unique_users": unique_use*s,
        "revenue": revenue,
   *    "top_user": top_user
    }

