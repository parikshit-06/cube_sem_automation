import requests
from bs4 import BeautifulSoup
import yaml
import openai   # Assuming OpenAI API for LLM
import os
import json

CONFIG_PATH = "config.yaml"
OUTPUT_PATH = "../outputs/seed_keywords.json"

# Load config
with open(CONFIG_PATH, "r") as f:
    config = yaml.safe_load(f)

# OpenAI setup
## add a OPENAI API key
# in the terminal run: $scho OPENAI_API_KEY=your_openai_api_key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise ValueError("Set OPENAI_API_KEY environment variable.")
openai.api_key = OPENAI_API_KEY

def scrape_text_from_url(url, max_length=5000):
    try:
        r = requests.get(url, timeout=10)
        r.raise_for_status()
        soup = BeautifulSoup(r.text, "html.parser")
        # Extract visible text only, join with spaces
        texts = soup.stripped_strings
        full_text = " ".join(texts)
        return full_text[:max_length]
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return ""

def generate_seed_keywords(brand_website, competitor_websites, service_locations, target_languages):
    # Fetch content for prompt
    brand_text = scrape_text_from_url(brand_website)
    competitor_texts = [scrape_text_from_url(url) for url in competitor_websites]

    prompt = f"""
You are a marketing expert. Given the following information, generate a list of 15-20 seed keywords (single words or short phrases) that best represent the brand’s products/services and competitive space for the India market.

Brand Website Content: {brand_text}

Competitor Websites Content: {" ".join(competitor_texts)}

Service Locations: {", ".join(service_locations)}

Target Languages: {", ".join(target_languages)}

Return the keywords as a JSON list without explanation.
"""

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=150,
    )
    # Parse the JSON list from the response
    try:
        content = response['choices'][0]['message']['content']
        keywords = json.loads(content)
        return keywords
    except Exception as e:
        print(f"Error parsing LLM output: {e}")
        print("Raw output was:", content)
        return []

def main():
    brand_website = config["brand_website"]
    competitor_websites = config["competitor_websites"]
    service_locations = config["service_locations"]
    target_languages = config["target_languages"]

    keywords = generate_seed_keywords(brand_website, competitor_websites, service_locations, target_languages)
    print(f"Generated {len(keywords)} seed keywords.")
    # Save to output
    with open(OUTPUT_PATH, "w") as f:
        json.dump(keywords, f, indent=2)
    print(f"Seed keywords saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
