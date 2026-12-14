import requests
import pandas as pd

session = requests.Session()

headers = {
    'Referer': 'https://earthquake.usgs.gov/fdsnws/event/1/',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36'
}

params = {
    'format': 'geojson',
    'starttime': '2014-01-01',
    'endtime': '2014-01-02',
}

response = requests.get('https://earthquake.usgs.gov/fdsnws/event/1/query', params=params, headers=headers)

#print(response.json())

earthquakes = response.json()["features"]

records = []

for earthquake in earthquakes:
    record = {}
    record["earthquake_id"] = earthquake['id']
    record["magnitude"] = earthquake['properties']['mag']
    record["location"] = earthquake['properties']['place']
    record["longitude"] = earthquake['geometry']['coordinates'][0]
    record["latitute"] = earthquake['geometry']['coordinates'][1]
    record["depth"] = earthquake['geometry']['coordinates'][2]
    records.append(record)

df = pd.DataFrame(records)

print(df)