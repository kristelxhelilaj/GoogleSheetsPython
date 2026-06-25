from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
import os.path

from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

SPREADSHEET_ID = "1SZBpZSZA5CcaxpxKExXyAPI5_9yEvB7-QDpQiPaslr4"

creds = None

if os.path.exists('token.json'):
    creds = Credentials.from_authorized_user_file(
        'token.json',
        SCOPES
    )

if not creds or not creds.valid:
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())
    else:
        flow = InstalledAppFlow.from_client_secrets_file(
            'credentials.json',
            SCOPES
        )
        creds = flow.run_local_server(port=0)

    with open('token.json', 'w') as token:
        token.write(creds.to_json())

service = build('sheets', 'v4', credentials=creds)

result = service.spreadsheets().values().get(
    spreadsheetId="1SZBpZSZA5CcaxpxKExXyAPI5_9yEvB7-QDpQiPaslr4",
    range="A2:B"
).execute()

names = result.get('values', [])
from datetime import datetime

for i, row in enumerate(names, start=2):

    name = row[0]

    if len(row) > 1 and row[1]:
        continue

    print(name)

    service.spreadsheets().values().update(
        spreadsheetId=SPREADSHEET_ID,
        range=f'B{i}',
        valueInputOption='RAW',
        body={
            'values': [[datetime.now().strftime("%Y-%m-%d %H:%M:%S")]]
        }
    ).execute()
    result = service.spreadsheets().values().get(
    spreadsheetId=SPREADSHEET_ID,
    range="A2:B"
).execute()
result = service.spreadsheets().values().get(
    spreadsheetId=SPREADSHEET_ID,
    range="A2:B"
).execute()

rows = result.get('values', [])

print("\nName\t\tRegistered Time")
print("-" * 40)

for row in rows:
    name = row[0]

    if len(row) > 1:
        reg_time = row[1]
    else:
        reg_time = "Not Registered"

    print(f"{name}\t\t{reg_time}")

