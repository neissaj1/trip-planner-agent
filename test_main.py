"""Tests for the API. Run them all with: python -m pytest"""

from contextlib import contextmanager

import pytest
from fastapi.testclient import TestClient

import database
import main

MADRID = {
    "city": "Madrid",
    "days": 2,
    "interests": ["music"],
    "budget": "low",
    "pace": "relaxed",
}


@pytest.fixture
def client(monkeypatch):
    """A pretend browser for the app, using an empty temporary trips table."""
    with database.connect() as conn:
        # While this connection is open, "trips" means this temporary copy.
        # The real table is never touched.
        conn.execute("create temporary table trips (like public.trips including all)")
        conn.commit()

        @contextmanager
        def connect_to_test_table():
            with conn.transaction():
                yield conn

        monkeypatch.setattr(main, "connect", connect_to_test_table)
        yield TestClient(main.app)

        conn.execute("drop table pg_temp.trips")


def test_health(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_no_trips_gives_empty_list(client):
    response = client.get("/trips")

    assert response.status_code == 200
    assert response.json() == []


def test_saved_trip_can_be_read_back(client):
    response = client.post("/trips", json=MADRID)
    saved = response.json()

    assert response.status_code == 201
    assert saved["id"] == 1
    assert saved["city"] == "Madrid"
    assert saved["interests"] == ["music"]
    assert client.get("/trips").json() == [saved]


def test_newest_trip_comes_first(client):
    client.post("/trips", json=MADRID)
    client.post("/trips", json=MADRID | {"city": "Lisbon"})

    cities = [trip["city"] for trip in client.get("/trips").json()]

    assert cities == ["Lisbon", "Madrid"]


@pytest.mark.parametrize("days", [1, 14])
def test_shortest_and_longest_trips_are_allowed(client, days):
    response = client.post("/trips", json=MADRID | {"days": days})

    assert response.status_code == 201


@pytest.mark.parametrize(
    "bad_value",
    [
        {"days": 0},
        {"days": 15},
        {"days": "banana"},
        {"city": "   "},
        {"interests": []},
        {"budget": "free"},
        {"pace": "sprint"},
        {"start_date": "soon"},
    ],
    ids=str,
)
def test_bad_trip_is_rejected_and_not_saved(client, bad_value):
    response = client.post("/trips", json=MADRID | bad_value)

    assert response.status_code == 422
    assert client.get("/trips").json() == []


def test_sql_typed_as_a_city_is_saved_as_plain_text(client):
    city = "x'); drop table trips; --"

    response = client.post("/trips", json=MADRID | {"city": city})

    assert response.status_code == 201
    assert client.get("/trips").json()[0]["city"] == city
