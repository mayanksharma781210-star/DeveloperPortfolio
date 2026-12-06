import urllib.request
import json

url = "https://github.com"
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})

with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode())

with open("API/github_profile.json", "w") as f:
    json.dump(data, f, indent=4)

print("API Data saved successfully to API/github_profile.json!")
