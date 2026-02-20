# firecrawl_scraper.py
import requests
import time
import os

FIRECRAWL_API_KEY = os.getenv("FIRECRAWL_API_KEY")

def scrape_with_firecrawl(urls, batch_size=5, delay=2):
    scraped_data = {}
    endpoint = "https://api.firecrawl.dev/v1/scrape"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {FIRECRAWL_API_KEY}"
    }

    for i in range(0, len(urls), batch_size):
        batch = urls[i:i + batch_size]
        for url in batch:
            try:
                response = requests.post(endpoint, headers=headers, json={"url": url})
                response.raise_for_status()
                scraped_data[url] = response.json().get("markdown", "")
            except Exception as e:
                print(f"[Firecrawl Error] URL: {url} - {e}")
            time.sleep(delay)
    return scraped_data