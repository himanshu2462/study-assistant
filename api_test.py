import requests

r = requests.post(
    "http://127.0.0.1:8000/notes",
    json={"title": "Gitt", "content": "version control"},
    timeout=5,
)
print(r.status_code, r.json())



r = requests.delete("http://127.0.0.1:8000/notes/Temp", timeout=5)
print(r.status_code, r.json())