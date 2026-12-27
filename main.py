from fastapi import FastAPI

from database import connect
from models import NewTrip, Trip

app = FastAPI(title="Trip Planner Agent")


@app.get("/health")
def health():
    """Answer "are you running?" without touching the database."""
    return {"status": "ok"}


@app.post("/trips", status_code=201)
def create_trip(trip: NewTrip) -> Trip:
    """Save a new trip and return it with its id."""
    with connect() as conn:
        return conn.execute(
            """
            insert into trips (city, days, start_date, interests, budget, pace)
            values (%(city)s, %(days)s, %(start_date)s, %(interests)s, %(budget)s, %(pace)s)
            returning *
            """,
            trip.model_dump(),
        ).fetchone()


@app.get("/trips")
def list_trips() -> list[Trip]:
    """Return all saved trips, newest first."""
    with connect() as conn:
        return conn.execute("select * from trips order by created_at desc").fetchall()
