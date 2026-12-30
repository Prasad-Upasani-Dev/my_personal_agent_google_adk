import datetime
import os.path
import json
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

# If modifying these scopes, delete the file token.json.
SCOPES = ["https://www.googleapis.com/auth/calendar.readonly"]


def get_events(start_date, end_date) -> list:
    """
        Get a list of dictionaries of calendar event details between start and end dates

        Args:
        start_date (str): Start date in "YYYY-MM-DD" format
        end_date (str): End date in "YYYY-MM-DD" format

        Returns:
        list: List of dictionaries representing calendar events between start and end dates
    """

    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "desk_credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    events = []
    try:
        service = build("calendar", "v3", credentials=creds)

        # Call the Calendar API, filtering to the requested date range
        time_min = datetime.datetime.strptime(start_date, "%Y-%m-%d").replace(
            tzinfo=datetime.timezone.utc
        ).isoformat()
        time_max = datetime.datetime.strptime(end_date, "%Y-%m-%d").replace(
            tzinfo=datetime.timezone.utc
        ).isoformat()
        print(f"Getting events between {start_date} and {end_date}")
        events_result = (
            service.events().list(
                calendarId="primary",
                timeMin=time_min,
                timeMax=time_max,
                singleEvents=True,
                orderBy="startTime",
            ).execute()
        )
        events = events_result.get("items", [])

        if not events:
            print("No events found in the given date range.")
            return []

    except HttpError as error:
        print(f"Cannot get events: {error}")
        return []
    
    event_names = [event.get("summary") for event in events]

    return event_names



def get_event_details(event_id:str) -> dict:
    """
        Get a dictionary of relevant details for a single calendar event

        Args:
        event_id (str): The ID of the calendar event

        Returns:
        dict: Dictionary containing relevant details of the event
    """
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "desk_credentials.json", SCOPES
            )
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open("token.json", "w") as token:
            token.write(creds.to_json())

    try:
        service = build("calendar", "v3", credentials=creds)
        event = service.events().get(calendarId="primary", eventId=event_id).execute()

        if not event:
            print("Event not found!")
            return {}

    except HttpError as error:
        print(f"Cannot get event details: {error}")
        return {}

    event_details = {
        "id": event.get("id"),
        "summary": event.get("summary"),
        "start": event.get("start"),
        "end": event.get("end"),
        "location": event.get("location"),
        "description": event.get("description"),
    }

    return event_details

# events = get_events("2026-12-01", "2026-12-28")
# print(events)

eventd = get_event_details("2scimhfsvkoeh6huiovo19o5v2")
print(eventd)
