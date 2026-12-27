from datetime import date, datetime
from typing import Annotated, Literal

from pydantic import BaseModel, Field, StringConstraints

# Text with spaces trimmed from both ends, and at least one character left.
NonBlankText = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1)]


class NewTrip(BaseModel):
    """What someone sends to create a trip."""

    city: NonBlankText
    days: int = Field(ge=1, le=14)
    start_date: date | None = None
    interests: list[NonBlankText] = Field(min_length=1)
    budget: Literal["low", "medium", "high"]
    pace: Literal["relaxed", "balanced", "packed"]


class Trip(NewTrip):
    """A saved trip, including what the database adds."""

    id: int
    created_at: datetime
