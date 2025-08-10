import json
import yaml
import pandas as pd

CONFIG_PATH = "config.yaml"
FILTERED_KEYWORDS_PATH = "../outputs/keyword_ideas_filtered.csv"
OUTPUT_BIDS_PATH = "../outputs/shopping_cpc_bids.csv"

def load_config(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def adjust_bid_for_competition(bid, competition_level):
    # Simple adjustment factor based on competition
    # LOW: 0.9, MEDIUM: 1.0, HIGH: 1.1 (tune as per your data)
    factor_map = {"LOW": 0.9, "MEDIUM": 1.0, "HIGH": 1.1}
    return bid * factor_map.get(competition_level.upper(), 1.0)

def main():
    config = load_config(CONFIG_PATH)
    shopping_budget = config.get("shopping_ads_budget", 1000)  # default $1000
    conversion_rate = config.get("expected_conversion_rate", 0.02)  # 2% default

    df = pd.read_csv(FILTERED_KEYWORDS_PATH)

    # Calculate target CPA based on budget and estimated conversions
    # Assuming total conversions = shopping_budget * conversion_rate (simplified)
    # So max CPA = budget / estimated conversions = 1 / conversion_rate
    # For now, use a fixed Target CPA or tune as needed
    target_cpa = shopping_budget / (shopping_budget * conversion_rate)  # simplifies to 1/conversion_rate
    # But this is nonsensical in this form, better to specify target CPA separately or use industry avg

    # Instead, assume a fixed Target CPA (e.g., $50 per conversion)
    target_cpa = config.get("target_cpa", 50)

    bids = []
    for _, row in df.iterrows():
        # Calculate base target CPC = target CPA * conversion rate
        base_cpc = target_cpa * conversion_rate
        
        # Adjust base CPC within low/high bid range from keyword data
        low_bid = row.get("low_bid", base_cpc)
        high_bid = row.get("high_bid", base_cpc)
        
        # Use the midpoint as a baseline
        midpoint_bid = (low_bid + high_bid) / 2

        # Adjust for competition
        adj_bid = adjust_bid_for_competition(midpoint_bid, row.get("competition", "MEDIUM"))

        # Ensure bid does not exceed target CPC
        suggested_cpc = min(adj_bid, base_cpc)

        bids.append({
            "keyword": row["text"],
            "avg_monthly_searches": row["avg_monthly_searches"],
            "competition": row["competition"],
            "low_bid": low_bid,
            "high_bid": high_bid,
            "suggested_cpc": round(suggested_cpc, 2)
        })

    bid_df = pd.DataFrame(bids)
    bid_df.to_csv(OUTPUT_BIDS_PATH, index=False)
    print(f"Suggested CPC bids saved to {OUTPUT_BIDS_PATH}")

if __name__ == "__main__":
    main()
