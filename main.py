from fastapi import FastAPI, Header, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from collections import defaultdict

app = FastAPI()

# Allow browser/grader to call your API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

API_KEY = "ak_ctdmmgbfz7ve283cck729y"
EMAIL = "23f3002843@ds.study.iitm.ac.in"

class Event(BaseModel):
    user: str
    amount: float
    ts: int

class AnalyticsRequest(BaseModel):
    events: List[Event]

@app.get("/")
def home():
    return {
        "message": "POST analytics API is running. Use POST /analytics"
    }

@app.post("/analytics")
def analytics(
    body: AnalyticsRequest,
    x_api_key: str = Header(default=None, alias="X-API-Key")
):
    # Check API key
    if x_api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

    events = body.events

    total_events = len(events)

    unique_users_set = set()
    revenue = 0
    user_totals = defaultdict(float)

    for event in events:
        unique_users_set.add(event.user)

        # Only positive amount is counted as revenue
        if event.amount > 0:
            revenue += event.amount
            user_totals[event.user] += event.amount

    unique_users = len(unique_users_set)

    # Find user with highest positive amount total
    if user_totals:
        top_user = max(user_totals, key=user_totals.get)
    else:
        top_user = ""

    return {
        "email": EMAIL,
        "total_events": total_events,
        "unique_users": unique_users,
        "revenue": revenue,
        "top_user": top_user
    }
