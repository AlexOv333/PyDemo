import requests

record = requests.get("https://google.com")

print(record.text)