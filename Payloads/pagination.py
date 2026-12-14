from bs4 import BeautifulSoup
import requests
import pandas as pd

next_pag_navigation_URL = "https://www.scrapethissite.com/pages/forms/"
TIMEOUT = 30
headers = []
rows = []

response = requests.get(next_pag_navigation_URL,timeout=TIMEOUT)

response.raise_for_status()

soup = BeautifulSoup(response.text,"html.parser")

table = soup.find('table', attrs={'class':'table'})

for th in table.find_all('th'):
    headers.append(th.get_text(strip=True))

while True:
    page_num = soup.find('a', attrs={'aria-label':'Next'})
    if not page_num:
        break
    next_pag_navigation_URL = "https://www.scrapethissite.com" + page_num['href']
    print(next_pag_navigation_URL)
    response = requests.get(next_pag_navigation_URL,timeout=TIMEOUT)

    response.raise_for_status()

    soup = BeautifulSoup(response.text,"html.parser")

    table = soup.find('table', attrs={'class':'table'})

    for tr in table.find_all('tr', attrs={'class':'team'}):
        cells = tr.find_all('td')
        if cells:
            row = [cell.get_text(strip=True) for cell in cells]
            rows.append(row)

df = pd.DataFrame(rows,columns=headers)

print(df)

