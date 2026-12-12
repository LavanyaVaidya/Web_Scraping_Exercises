
import requests
import re
import json
from bs4 import BeautifulSoup


URL = (
    "https://gats.pjm-eis.com/gats2/PublicReports/"
    "RenewableGeneratorsRegisteredinGATS"
)

# These are website-specific protocol values observed in the browser request.
GRID_NAME = "GridView"
GRID_WIDTH = 2700
WINDOWS_STATE = "0:0:-1:0:0:0:-10000:-10000:1:0:0:0"


def extract_callback_state(html):
    """
    Extract the current DevExpress callbackState from the initial HTML.
    """
    match = re.search(
        r"'stateObject'\s*:\s*\{.*?"
        r"'callbackState'\s*:\s*'([^']+)'",
        html,
        re.DOTALL
    )

    if not match:
        raise ValueError("Could not find callbackState in initial HTML.")

    return match.group(1)


def build_page_payload(callback_state, page_number):
    """
    Construct the DevExpress GridView callback payload.

    DevExpress pager indexes are zero-based:
    page 1 -> PN0
    page 2 -> PN1
    page 3 -> PN2
    """

    page_index = page_number - 1

    # Grid state sent as the GridView form field.
    grid_state = {
        "resizingState": json.dumps(
            {"ctrlWidth": GRID_WIDTH},
            separators=(",", ":")
        ),
        "keys": [],
        "callbackState": callback_state
    }

    # Callback argument: fixed protocol structure + requested page index.
    callback_argument = (
        'c0:KV|2;[];'
        'CT|2;{};'
        f'CR|18;{{"ctrlWidth":{GRID_WIDTH}}};'
        f'GB|20;12|PAGERONCLICK3|PN{page_index};'
    )

    payload = {
        "DXCallbackName": GRID_NAME,
        "__DXCallbackArgument": callback_argument,

        GRID_NAME: json.dumps(
            grid_state,
            separators=(",", ":")
        ),

        f"{GRID_NAME}$custwindowState": json.dumps({
            "windowsState": WINDOWS_STATE
        }),

        f"{GRID_NAME}$DXPagerBottom$PSP": json.dumps({
            "selectedItemIndexPath": str(page_number),
            "checkedState": ""
        }),

        "DXMVCEditorsValues": "{}"
    }

    return payload


def extract_second_row(response_text):
    """
    Extract the second data row from the DevExpress callback HTML.
    """

    marker = "/*DXHTML*/"

    if marker not in response_text:
        raise ValueError(
            "The response does not contain the expected "
            "DevExpress HTML marker. Response begins with:\n"
            + response_text[:1000]
        )

    # The callback response contains HTML after this marker.
    html_fragment = response_text.split(marker, 1)[1]

    soup = BeautifulSoup(html_fragment, "html.parser")

    table = soup.find(
        "table",
        id="GridView_DXMainTable"
    )

    if table is None:
        raise ValueError("Could not find the GridView table.")

    # Select only actual data rows, not header or pager rows.
    rows = table.select("tr[id^='GridView_DXDataRow']")

    if len(rows) < 2:
        raise ValueError(
            f"Expected at least 2 data rows, but found {len(rows)}."
        )

    second_row = rows[1]

    values = [
        cell.get_text(" ", strip=True)
        for cell in second_row.find_all(
            "td",
            recursive=False
        )
    ]

    return second_row.get("id"), values


def main():

    session = requests.Session()

    session.headers.update({
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/158.0.0.0 Safari/537.36"
        ),
        "Referer": URL
    })

    # STEP 1: Initial GET request.
    print("Sending initial GET request...")

    initial_response = session.get(
        URL,
        timeout=(30, 240)
    )

    initial_response.raise_for_status()

    initial_html = initial_response.text

    print("Initial page received.")
    print("Status:", initial_response.status_code)

    # STEP 2: Extract the callback state from the initial HTML.
    callback_state = extract_callback_state(initial_html)

    print("Callback state extracted.")
    print("Callback state length:", len(callback_state))

    # STEP 3: Build the request for page 2.
    requested_page = 2

    payload = build_page_payload(
        callback_state,
        requested_page
    )

    print("Requesting page", requested_page, "...")

    # STEP 4: Send the AJAX callback request.
    callback_response = session.post(
        initial_response.url,
        data=payload,
        headers={
            "X-Requested-With": "XMLHttpRequest"
        },
        timeout=(30, 240)
    )

    callback_response.raise_for_status()

    print("Callback response received.")
    print("Status:", callback_response.status_code)
    print("Response length:", len(callback_response.text))

    # STEP 5: Extract the second data row on page 2.
    row_id, values = extract_second_row(
        callback_response.text
    )

    print("\nSecond data row on page 2")
    print("Row ID:", row_id)

    print("\nColumn values:")

    for index, value in enumerate(values, start=1):
        print(f"{index}. {value}")


if __name__ == "__main__":
    main()
