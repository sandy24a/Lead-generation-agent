from dotenv import load_dotenv
load_dotenv() # Load .env file once at the very beginning

import os
import sys
# from dotenv import load_dotenv # Removed duplicate import and call

# Ensure submodules can be found
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.query_generator import generate_search_prompt
from utils.web_search import search_serper
from utils.firecrawl_scraper import scrape_with_firecrawl
from agents.markdown_parser import extract_lead_data
from utils.exporter import export_to_excel_and_json
import json

# Step 1: Input Setup
industry = "Insurance"
geography = "USA"
revenue_range = (100_000_000, 1_000_000_000)
employee_range = (100, 5000)
keywords = ["life", "auto", "term plans"]

# Step 2: Generate Search Prompt
print("🔍 Generating search query...")
search_prompt = generate_search_prompt(industry, geography, revenue_range, employee_range, keywords)
print("Search Prompt:", search_prompt)

# Step 3: Search via Serper.dev
print("\n🌐 Performing search via Serper.dev...")
urls = search_serper(search_prompt, num_results=20)
print(f"Retrieved {len(urls)} URLs.")

# Step 4: Scrape via Firecrawl
print("\n🧲 Scraping content from URLs...")
scraped_data = scrape_with_firecrawl(urls, batch_size=5, delay=2)

# Step 5: Extract Lead Data
print("\n📦 Extracting leads...")
leads = []
for url, markdown in scraped_data.items():
    if markdown:
        try:
            raw_json = extract_lead_data(markdown)
            parsed_json = json.loads(raw_json)
            parsed_json["source_url"] = url
            leads.append(parsed_json)
        except Exception as e:
            print(f"❌ Error parsing lead from {url}: {e}")

print(f"\n✅ Extracted {len(leads)} valid leads.")

# Step 6: Export
print("\n📁 Exporting results to Excel and JSON...")
export_to_excel_and_json(leads, "leads.xlsx", "leads.json")
print("\n🚀 Done!")