import requests
import os

SERPER_API_KEY = os.getenv("SERPER_API_KEY")

def search_serper(query, num_results=20):
    url = "https://google.serper.dev/search"
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }
    payload = {
        "q": query,
        "num": num_results
    }
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        results = response.json().get("organic", [])
        return [item["link"] for item in results]
    except Exception as e:
        print(f"[Serper Error] {e}")
        return []
