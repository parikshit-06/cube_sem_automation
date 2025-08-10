# SEM Automation Project

## Overview

This project automates building a structured SEM campaign plan leveraging Search, Shopping, and Performance Max (PMax) campaigns. It integrates:

- Google Ads API for keyword discovery and campaign creation
- Large Language Models (LLMs) for seed keyword generation and dynamic ad copy creation
- Config-driven pipeline designed specifically for the India market (can be adapted)

---

## Folder Structure

```

sem_automation/
├── config.yaml               # Config file for brand info, budgets, and settings
├── google-ads.yaml           # Google Ads API credentials (not included for security)
├── requirements.txt          # Python dependencies
├── README.md                 # This file
├── scripts/
│   ├── 01_input_validation.py
│   ├── 02_seed_keyword_generation.py
│   ├── 03_keyword_fetch_google_ads.py
│   ├── 04_keyword_filtering.py
│   ├── 05_keyword_clustering.py
│   ├── 06_generate_pmax_themes.py
│   ├── 07_calculate_shopping_cpc.py
│   ├── 08_create_campaigns.py       # Campaign creation example scripts
│   └── 09_generate_ad_copy.py       # Dynamic ad copy generation using LLM
└── outputs/
    ├── keyword_ideas_raw.json
    ├── keyword_ideas_filtered.csv
    ├── ad_groups.json
    ├── pmax_themes.json
    ├── shopping_cpc_bids.csv
    └── campaign_creation_logs.txt

````

---

## Setup Instructions

1. **Install Python dependencies**

```bash
pip install -r requirements.txt
````

2. **Configure `config.yaml`**

Fill in your brand details, competitor URLs, service locations, and budget allocations. Example:

```yaml
brand_website: "https://examplebrand.com"
competitor_website: "https://competitor.com"
service_locations:
  - Mumbai
  - Bangalore
shopping_ads_budget: 1500
search_ads_budget: 2000
pmax_ads_budget: 1000
expected_conversion_rate: 0.02
target_cpa: 50
```

3. **Setup Google Ads API Credentials**

* Create your `google-ads.yaml` file with your developer token, OAuth client ID, client secret, refresh token, and customer ID.
* Follow [Google Ads API documentation](https://developers.google.com/google-ads/api/docs/first-call/oauth-cloud) for OAuth token generation.

4. **Set OpenAI API Key**

Export your OpenAI API key in your shell environment:

```bash
$echo OPENAI_API_KEY="your_openai_api_key_here"
```

---

## Running the Pipeline

Run the scripts sequentially:

```bash
python scripts/01_input_validation.py
python scripts/02_seed_keyword_generation.py
python scripts/03_keyword_fetch_google_ads.py
python scripts/04_keyword_filtering.py
python scripts/05_keyword_clustering.py
python scripts/06_generate_pmax_themes.py
python scripts/07_calculate_shopping_cpc.py
python scripts/08_create_campaigns.py
python scripts/09_generate_ad_copy.py
```

Outputs will be saved in the `outputs/` directory.

---

## Notes

* **Google Ads API** requires valid credentials and permissions; without proper setup, scripts that call the API will fail.
* The **LLM integration** uses OpenAI’s API for seed keyword generation and ad copy creation.
* This is a modular, configurable system designed to be extended and improved.
* Error handling and rate limiting are minimal — further production hardening recommended.
* Campaign creation scripts are provided as templates; adjust them for your account specifics and validation needs.

---
