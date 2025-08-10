import json
import yaml
from google.ads.googleads.client import GoogleAdsClient
from google.ads.googleads.errors import GoogleAdsException

CONFIG_PATH = "config.yaml"
SEED_KEYWORDS_PATH = "../outputs/seed_keywords.json"
OUTPUT_PATH = "../outputs/keyword_ideas_raw.json"

def load_seed_keywords(path):
    with open(path, "r") as f:
        return json.load(f)

def load_config(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def get_keyword_ideas(client, customer_id, seed_keywords, location_ids, language_id):
    keyword_plan_idea_service = client.get_service("KeywordPlanIdeaService")
    
    # Construct request
    request = client.get_type("GenerateKeywordIdeasRequest")
    request.customer_id = customer_id
    request.language = language_id

    # Location criteria
    for loc_id in location_ids:
        location = client.get_type("LocationInfo")
        location.geo_target_constant = client.get_service("GeoTargetConstantService").geo_target_constant_path(loc_id)
        request.geo_target_constants.append(location.geo_target_constant)

    # Keyword seed
    request.keyword_seed.keywords.extend(seed_keywords)

    response = keyword_plan_idea_service.generate_keyword_ideas(request=request)

    results = []
    for idea in response:
        metrics = idea.keyword_idea_metrics
        results.append({
            "text": idea.text,
            "avg_monthly_searches": metrics.avg_monthly_searches if metrics.HasField("avg_monthly_searches") else 0,
            "competition": metrics.competition.name if metrics.HasField("competition") else "UNKNOWN",
            "low_top_of_page_bid_micros": metrics.low_top_of_page_bid_micros if metrics.HasField("low_top_of_page_bid_micros") else 0,
            "high_top_of_page_bid_micros": metrics.high_top_of_page_bid_micros if metrics.HasField("high_top_of_page_bid_micros") else 0,
        })
    return results

def main():
    config = load_config(CONFIG_PATH)
    seed_keywords = load_seed_keywords(SEED_KEYWORDS_PATH)

    # Initialize Google Ads client
    client = GoogleAdsClient.load_from_storage("google-ads.yaml")
    # Replace with your Google Ads customer ID
    customer_id = "INSERT_CUSTOMER_ID"

    # Location IDs for India (example: India geo target constant ID = 23424848)
    # You can find these IDs via Google Ads API GeoTargetConstantService
    # For metro cities, add their respective geo target IDs
    location_ids = [23424848]  # India country-level geo target ID

    # Language ID for English (en) is 1000, Hindi (hi) is 1053 (Google Ads language codes)
    language_id = 1000  # Change or loop for multiple languages if needed

    print(f"Fetching keyword ideas for {len(seed_keywords)} seed keywords...")

    try:
        keyword_ideas = get_keyword_ideas(client, customer_id, seed_keywords, location_ids, language_id)
    except GoogleAdsException as ex:
        print(f"Google Ads API request failed: {ex}")
        return

    print(f"Received {len(keyword_ideas)} keyword ideas.")

    with open(OUTPUT_PATH, "w") as f:
        json.dump(keyword_ideas, f, indent=2)
    print(f"Keyword ideas saved to {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
