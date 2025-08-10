import yaml
import re
import sys

CONFIG_PATH = "config.yaml"

def is_valid_url(url: str) -> bool:
    # Simple regex to validate URL format
    regex = re.compile(
        r'^(https?:\/\/)?'            # http:// or https:// (optional)
        r'(([A-Za-z0-9-]+\.)+[A-Za-z]{2,})'  # domain
        r'(\/[^\s]*)?$'               # optional path
    )
    return re.match(regex, url) is not None

def validate_config(config):
    errors = []

    # brand_website
    if "brand_website" not in config:
        errors.append("Missing 'brand_website'")
    elif not is_valid_url(config["brand_website"]):
        errors.append(f"Invalid brand_website URL: {config['brand_website']}")

    # competitor_websites
    if "competitor_websites" not in config:
        errors.append("Missing 'competitor_websites'")
    elif not isinstance(config["competitor_websites"], list) or len(config["competitor_websites"]) == 0:
        errors.append("'competitor_websites' must be a non-empty list")
    else:
        for url in config["competitor_websites"]:
            if not is_valid_url(url):
                errors.append(f"Invalid competitor website URL: {url}")

    # service_locations
    if "service_locations" not in config:
        errors.append("Missing 'service_locations'")
    elif not isinstance(config["service_locations"], list) or len(config["service_locations"]) == 0:
        errors.append("'service_locations' must be a non-empty list of strings")

    # budgets
    if "budgets" not in config:
        errors.append("Missing 'budgets'")
    else:
        budgets = config["budgets"]
        for key in ["shopping_ads", "search_ads", "pmax_ads"]:
            if key not in budgets:
                errors.append(f"Missing budget: '{key}'")
            else:
                try:
                    val = float(budgets[key])
                    if val <= 0:
                        errors.append(f"Budget '{key}' must be positive")
                except:
                    errors.append(f"Budget '{key}' must be a number")

    # conversion_rate
    if "conversion_rate" not in config:
        errors.append("Missing 'conversion_rate'")
    else:
        try:
            cr = float(config["conversion_rate"])
            if not (0 < cr < 1):
                errors.append("'conversion_rate' must be a float between 0 and 1")
        except:
            errors.append("'conversion_rate' must be a number")

    # currency
    if "currency" not in config:
        errors.append("Missing 'currency'")
    elif not isinstance(config["currency"], str) or len(config["currency"]) == 0:
        errors.append("'currency' must be a non-empty string")

    # target_languages
    if "target_languages" not in config:
        errors.append("Missing 'target_languages'")
    elif not isinstance(config["target_languages"], list) or len(config["target_languages"]) == 0:
        errors.append("'target_languages' must be a non-empty list of strings")

    return errors

def main():
    try:
        with open(CONFIG_PATH, "r") as f:
            config = yaml.safe_load(f)
    except Exception as e:
        print(f"Error loading {CONFIG_PATH}: {e}")
        sys.exit(1)

    errors = validate_config(config)
    if errors:
        print("Config validation failed with errors:")
        for err in errors:
            print(f"  - {err}")
        sys.exit(1)
    else:
        print("Config validation successful.")

if __name__ == "__main__":
    main()
