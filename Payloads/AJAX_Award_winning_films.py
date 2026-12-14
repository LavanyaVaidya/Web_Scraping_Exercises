import requests
from bs4 import BeautifulSoup
import pandas as pd
import re

session = requests.Session()

URL = 'https://www.scrapethissite.com/pages/ajax-javascript/'
response = session.get(URL)
all_data = []

soup = BeautifulSoup(response.text,"html.parser")

year_text_tag = soup.find(string=re.compile(r"Choose a Year to View Films",re.IGNORECASE))
print(year_text_tag)
year_text_tag_parent = year_text_tag.parent.parent

years = [year.get_text(strip=True) for year in year_text_tag_parent.find_all('a')]

headers = {
    'referer': 'https://www.scrapethissite.com/pages/ajax-javascript/',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36',
    'x-requested-with': 'XMLHttpRequest'
}

for year in years:

    params = {
        'ajax': 'true',
        'year': year,
    }

    response = requests.get(URL, params=params, headers=headers)

    print(response.json())

    all_data.extend(response.json())

df = pd.DataFrame(all_data)

print(df)