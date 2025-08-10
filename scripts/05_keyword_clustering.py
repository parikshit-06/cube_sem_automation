import json
import yaml
import pandas as pd
from sklearn.cluster import KMeans
from sentence_transformers import SentenceTransformer
import numpy as np

FILTERED_KEYWORDS_PATH = "../outputs/keyword_ideas_filtered.csv"
OUTPUT_GROUPS_PATH = "../outputs/ad_groups.json"
CONFIG_PATH = "config.yaml"

def load_config(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def load_filtered_keywords(path):
    return pd.read_csv(path)

def embed_keywords(keywords):
    model = SentenceTransformer('all-MiniLM-L6-v2')
    embeddings = model.encode(keywords, show_progress_bar=True)
    return embeddings

def cluster_keywords(embeddings, n_clusters):
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    kmeans.fit(embeddings)
    return kmeans.labels_

def suggest_match_type(keyword, search_volume):
    # Simple heuristic:
    if len(keyword.split()) > 2 and search_volume < 5000:
        return "Phrase"
    elif search_volume > 10000:
        return "Broad Modifier"
    else:
        return "Exact"

def main():
    config = load_config(CONFIG_PATH)
    df = load_filtered_keywords(FILTERED_KEYWORDS_PATH)
    
    keywords = df["text"].tolist()
    volumes = df["avg_monthly_searches"].tolist()

    # Number of clusters can be configurable or heuristically chosen
    n_clusters = min(10, max(2, len(keywords)//10))  

    embeddings = embed_keywords(keywords)
    labels = cluster_keywords(embeddings, n_clusters)

    df["cluster"] = labels

    ad_groups = {}
    for cluster_id in range(n_clusters):
        cluster_df = df[df["cluster"] == cluster_id]
        group_name = f"AdGroup_{cluster_id}"
        
        ad_groups[group_name] = []
        for _, row in cluster_df.iterrows():
            ad_groups[group_name].append({
                "keyword": row["text"],
                "match_type": suggest_match_type(row["text"], row["avg_monthly_searches"]),
                "avg_monthly_searches": row["avg_monthly_searches"],
                "low_bid": row["low_bid"],
                "high_bid": row["high_bid"]
            })

    # Save to JSON
    with open(OUTPUT_GROUPS_PATH, "w") as f:
        json.dump(ad_groups, f, indent=2)

    print(f"Keyword clusters/ad groups saved to {OUTPUT_GROUPS_PATH}")

if __name__ == "__main__":
    main()
