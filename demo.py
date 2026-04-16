import requests

record = requests.get("https://ya.ru")

print(record.text)