import json    #python built in saving / reading JSON files

from pathlib import Path #python built in handling filesystem paths

import requests #python library for making HTTP requests

URL = "https://api.weather.gov/alerts/active" # active NWS weather endpoint 

HEADERS = {"User-Agent":"nws-alert-pipeline (willsaaron17-max)"} # key required by NWS API to identify the client

OUTPUT_PATH = Path("docs/sample_payload.json") # path to save the fetched sample payload

response = requests.get(URL, headers=HEADERS,timeout=10) #makes HTTP GET request to the NWS API and saves under variable 'response'
response.raise_for_status() # raises an HTTPError if the HTTP request returned an unsuccessful status code
payload = response.json() #turns an Http JSON response into usable Python dictionary

with OUTPUT_PATH.open("w",encoding="utf-8")as f:
    json.dump(payload, f, indent = 2)