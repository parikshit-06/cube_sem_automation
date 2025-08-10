import json
import yaml
import pandas as pd

CONFIG_PATH = "config.yaml"
RAW_KEYWORDS_PATH = "../outputs/keyword_ideas_raw.json"
FILTERED_KEYWORDS_PATH = "../outputs/keyword_ideas_filtered.csv"

def load_config(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def load_raw_keywords(path):
    with open(path, "r") as f:
        return json.load(f)

def competition_to_numeric(level_str):
    mapping = {
        "LOW": 1,
        "MEDIUM": 2,
        "HIGH": 3,
        "UNKNOWN": 0
    }
    return mapping.get(level_str.upper(), 0)

def filter_and_rank_keywords(keywords, min_search_volume=500):
    # Convert to DataFrame for easier manipulation
    df = pd.DataFrame(keywords)

    # Convert bids from micros to currency units
    df["low_bid"] = df["low_top_of_page_bid_micros"] / 1_000_000
    df["high_bid"] = df["high_top_of_page_bid_micros"] / 1_000_000

    # Filter by minimum search volume
    df_filtered = df[df["avg_monthly_searches"] >= min_search_volume].copy()

    # Convert competition to numeric for sorting
    df_filtered["competition_num"] = df_filtered["competition"].apply(competition_to_numeric)

    # Calculate a simple priority score: search_volume / competition (higher better)
    # Avoid division by zero by adding 1
    df_filtered["priority_score"] = df_filtered["avg_monthly_searches"] / (df_filtered["competition_num"] + 1)

    # Sort descending by priority_score, then by avg_monthly_searches
    df_filtered = df_filtered.sort_values(by=["priority_score", "avg_monthly_searches"], ascending=False)

    # Select columns to output
    output_df = df_filtered[[
        "text",
        "avg_monthly_searches",
        "competition",
        "low_bid",
        "high_bid",
        "priority_score"
    ]]

    return output_df

def main():
    config = load_config(CONFIG_PATH)
    raw_keywords = load_raw_keywords(RAW_KEYWORDS_PATH)

    min_volume = 500  # Could also read from config if you want

    filtered_df = filter_and_rank_keywords(raw_keywords, min_search_volume=min_volume)
    filtered_df.to_csv(FILTERED_KEYWORDS_PATH, index=False)
    print(f"Filtered and ranked keywords saved to {FILTERED_KEYWORDS_PATH}")

if __name__ == "__main__":
    main()
