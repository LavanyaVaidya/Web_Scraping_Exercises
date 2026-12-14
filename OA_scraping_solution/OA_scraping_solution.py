import json
import re
from html import escape
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup


FERC_URL = "https://forms.ferc.gov/"
GATS_URL = (
    "https://gats.pjm-eis.com/gats2/PublicReports/"
    "RenewableGeneratorsRegisteredinGATS"
)
TIMEOUT = 60


def ferc_checksum():
    with requests.Session() as session:
        page = session.get(FERC_URL, timeout=TIMEOUT)
        page.raise_for_status()
        form = BeautifulSoup(page.content, "html.parser").select_one("#frmEFilingMenu")
        data = {
            field["name"]: field.get("value", "")
            for field in form.select('input[type="hidden"][name]')
        }
        data.update({
            "__EVENTTARGET": "ctl00$LinkButton1",
            "__EVENTARGUMENT": "",
            "ctl00$ItemIndex": "1",
        })
        viewer = session.post(urljoin(page.url, form["action"]), data=data, timeout=TIMEOUT)
        viewer.raise_for_status()

    checksum = BeautifulSoup(viewer.content, "html.parser").select_one("#Content1_txtFormViewSHA256")
    return " ".join(checksum.get_text().split())


def gats_second_row():
    with requests.Session() as session:
        page = session.get(GATS_URL, timeout=TIMEOUT)
        page.raise_for_status()
        callback_url = re.search(r"'callbackUrl'\s*:\s*'([^']+/GridViewPartial)'", page.text)[1]
        callback_state = re.search(r"'callbackState'\s*:\s*'([^']+)'", page.text)[1]
        grid_state = {
            "resizingState": "",
            "keys": [],
            "callbackState": callback_state,
            "groupLevelState": {},
            "selection": "",
        }
        data = {
            "DXCallbackName": "GridView",
            # PN1 is the pager's zero-based command for page 2.
            "__DXCallbackArgument": "c0:KV|2;[];GB|20;12|PAGERONCLICK3|PN1;",
            "GridView": escape(json.dumps(grid_state, separators=(",", ":"))),
            "DXMVCEditorsValues": "{}",
        }
        response = session.post(
            urljoin(page.url, callback_url),
            data=data,
            headers={"X-Requested-With": "XMLHttpRequest", "Referer": page.url},
            timeout=TIMEOUT,
        )
        response.raise_for_status()

    soup = BeautifulSoup(response.text.partition("/*DXHTML*/")[2], "html.parser")
    pager = soup.select_one("#GridView_DXPagerBottom .dxp-summary")
    if pager is None or not pager.get_text(strip=True).startswith("Page 2 of "):
        raise RuntimeError("GATS did not return page 2")
    rows = soup.select('#GridView_DXMainTable tr[id^="GridView_DXDataRow"]')
    return [cell.get_text(" ", strip=True) for cell in rows[1].find_all("td", recursive=False)]


if __name__ == "__main__":
    print(ferc_checksum())
    print(json.dumps(gats_second_row(), ensure_ascii=False))
