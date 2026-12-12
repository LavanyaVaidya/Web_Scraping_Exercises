import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://forms.ferc.gov/"

session = requests.Session()

# STEP 1: GET homepage
response = session.get(url, timeout=30)

print("GET status:", response.status_code)
print("GET URL:", response.url)

soup = BeautifulSoup(response.text, "html.parser")

# STEP 2: Collect hidden and other form inputs
payload = {}

for inp in soup.select("input[name]"):
    payload[inp["name"]] = inp.get("value") or ""

# STEP 3: Reproduce Form 1 Viewer click
payload["__EVENTTARGET"] = "ctl00$LinkButton1"
payload["__EVENTARGUMENT"] = ""
payload["ctl00$ItemIndex"] = "1"

# STEP 4: Find form action
form = soup.find("form")
post_url = urljoin(response.url, form.get("action", ""))

# STEP 5: Submit using the same session
result = session.post(
    post_url,
    data=payload,
    headers={
        "Referer": response.url
    },
    timeout=30
)

print("\nPOST status:", result.status_code)
print("POST URL:", result.url)
print("Content type:", result.headers.get("Content-Type"))
print("Response length:", len(result.text))
print("\nResponse preview:")
print(result.text[:1500])

html = result.text.lower()

keywords = [
    "form 1 viewer",
    "sha-256",
    "checksum",
    "cloudflare",
    "just a moment",
    "error",
    "exception"
]

for word in keywords:
    print(word, ":", word in html)


soup = BeautifulSoup(result.text, "html.parser")

# Find text containing SHA-256
for element in soup.find_all(string=True):
    if "sha-256" in element.lower() or "checksum" in element.lower():
        print(element.parent)
        print("--------------------")

label = soup.find(
    "td",
    string=lambda text: text and "SHA-256 Checksum:" in text
)

print(label.parent)
checksum = label.find_next("td").get_text(strip=True)

print("SHA-256:", checksum)