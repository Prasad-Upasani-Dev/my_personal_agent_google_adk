
def normalize_event_details(event: dict) -> dict:
    start = event.get("start") or {}
    end = event.get("end") or {}

    return {
        "event_id": event.get("id"),
        "title": event.get("summary") or "Untitled event",
        "start_time": start.get("dateTime") or start.get("date"),
        "end_time": end.get("dateTime") or end.get("date"),
        "timezone": start.get("timeZone") or end.get("timeZone"),
        "location": event.get("location") or "Not specified",
        "description": event.get("description") or "No description available",
        "status": event.get("status") or "unknown",
    }