"""In this program we will be grabbing json data from a pulbic api"""
import json
from urllib.request import urlopen
from urllib.error import URLError, HTTPError

# This line gets the response from a website, which will be in the form of a string
try:
    with urlopen("https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&per_page=50&page=1") as response:
        if response.status != 200:
            raise Exception(f"Unexpected HTTP status: {response.status}")

        source = response.read()

    # lets now load the response into a python object :)
    data = json.loads(source)
    print(json.dumps(data, indent=2))
except HTTPError as e:
    print(f"HTTP error occurred: {e.code} - {e.reason}")
except URLError as e:
    print(f"having a hard time connecting... please check your internet")
except Exception as e:
    print(f"An error occurred: {e}")

