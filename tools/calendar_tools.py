import datetime
from googleapiclient.errors import HttpError
from ..services.calendar_services import get_calendar_service
from ..utils.calendar_utils import normalize_event_details

def get_events(start_date: str, end_date: str) -> list[dict]:
    """
    Retrieve calendar events within an inclusive date range.

    Args:
        start_date: Start date in YYYY-MM-DD format.
        end_date: End date in YYYY-MM-DD format.

    Returns:
        List of normalized calendar event dictionaries.

    Raises:
        ValueError: Invalid dates or date range.
        RuntimeError: Calendar API request failure.
    """

    # 1. Validate input
    if not isinstance(start_date, str) or not start_date.strip():
        raise ValueError("A valid start date must be provided.")

    if not isinstance(end_date, str) or not end_date.strip():
        raise ValueError("A valid end date must be provided.")

    try:
        start = datetime.date.fromisoformat(start_date)
        end = datetime.date.fromisoformat(end_date)
    except ValueError as error:
        raise ValueError(
            "Dates must use the YYYY-MM-DD format."
        ) from error

    if start_date != start.isoformat() or end_date != end.isoformat():
        raise ValueError("Dates must use the YYYY-MM-DD format.")

    if end < start:
        raise ValueError("End date cannot be earlier than start date.")

    # 2. Get service
    service = get_calendar_service()

    # 3. Prepare date range
    time_min = datetime.datetime.combine(
        start,
        datetime.time.min,
        tzinfo=datetime.timezone.utc
    ).isoformat()

    time_max = datetime.datetime.combine(
        end + datetime.timedelta(days=1),
        datetime.time.min,
        tzinfo=datetime.timezone.utc
    ).isoformat()

    # 4. Retrieve events
    try:
        events_result = (
            service.events()
            .list(
                calendarId="primary",
                timeMin=time_min,
                timeMax=time_max,
                singleEvents=True,
                orderBy="startTime",
            )
            .execute()
        )

    except HttpError as error:
        raise RuntimeError(
            "Unable to retrieve Google Calendar events."
        ) from error

    # 5. Normalize events
    events = events_result.get("items", [])

    return [normalize_event_details(event) for event in events]


def get_event_details(event_id: str) -> dict:
    """
    Retrieve relevant details for a single Google Calendar event.

    Args:
        event_id: Google Calendar event ID.

    Returns:
        Dictionary containing normalized event details.

    Raises:
        ValueError: If the event ID is invalid or the event is not found.
        RuntimeError: If the Calendar API request fails.
    """

    # 1. Validate input
    if not isinstance(event_id, str) or not event_id.strip():
        raise ValueError("A valid event ID must be provided.")

    event_id = event_id.strip()

    # 2. Get authenticated service
    service = get_calendar_service()

    # 3. Retrieve event
    try:
        event = (
            service.events()
            .get(calendarId="primary", eventId=event_id)
            .execute()
        )

    except HttpError as error:
        if error.resp.status == 404:
            raise ValueError("Calendar event not found.") from error

        raise RuntimeError(
            "Unable to retrieve Google Calendar event details."
        ) from error

    # 4. Normalize response
    return normalize_event_details(event)

# events = get_events("2026-12-01", "2026-12-28")
# print(events)

eventd = get_event_details("2scimhfsvkoeh6huiovo19o5v2")
print(eventd)
