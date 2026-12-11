
import os
import time
import requests
from pathlib import Path
from dotenv import load_dotenv

# Load .env from the same folder as this Python file
env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(env_path)

API_KEY = os.getenv("DATA_GOV_API_KEY")

URL = "https://api.data.gov.in/resource/9ef84268-d588-465a-a308-a864a43d0070"

if not API_KEY:
    print("ERROR: API key not found in .env")
    raise SystemExit

params = {
    "api-key": API_KEY,
    "format": "json",
    "limit": 100,
    "offset": 0,
    "filters[state.keyword]": "Karnataka",
    "filters[commodity]": "Tomato"
}

headers = {
    "Accept": "application/json",
    "User-Agent": "AgriWise/1.0"
}

session = requests.Session()

print("AgriWise - Data.gov.in API Test")
print("--------------------------------")

for attempt in range(1, 4):

    try:
        print(f"\nAttempt {attempt}/3: Connecting...")

        response = session.get(
            URL,
            params=params,
            headers=headers,
            timeout=(15, 60)
        )

        print("HTTP Status:", response.status_code)
        print("Content Type:", response.headers.get("Content-Type"))
        print("Response Body:", repr(response.text[:2000]))

        if response.status_code == 200:
            data = response.json()

            print("\nSUCCESS! API connected.")
            print("Total records:", data.get("count"))
            print("Records:", data.get("records", []))
            break

        elif response.status_code in (502, 503, 504):
            print("Government API server is temporarily unavailable.")

        else:
            print("API returned an error. Check the response above.")
            break

    except requests.exceptions.Timeout:
        print("Request timed out.")

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)

    except ValueError:
        print("Server response is not valid JSON.")
        break

    if attempt < 3:
        print("Retrying in 5 seconds...")
        time.sleep(5)

else:
    print("\nAPI could not be reached after 3 attempts.")
    print("We should investigate server availability.")
