import json
import os
import openai

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
openai.api_key = OPENAI_API_KEY

INPUT_GROUPS_PATH = "../outputs/ad_groups.json"
OUTPUT_THEMES_PATH = "../outputs/pmax_themes.json"

def generate_theme(cluster_keywords):
    prompt = (
        "Given the following list of keywords, generate a concise campaign theme name "
        "that best summarizes the product category or use case they represent:\n\n"
        + "\n".join(cluster_keywords[:20]) +  # limit to first 20 keywords
        "\n\nTheme name:"
    )
    
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=15,
        temperature=0.3,
        n=1,
        stop=["\n"]
    )
    theme_name = response.choices[0].text.strip()
    return theme_name

def main():
    with open(INPUT_GROUPS_PATH, "r") as f:
        ad_groups = json.load(f)
    
    pmax_themes = {}
    for group_name, keywords_info in ad_groups.items():
        keywords = [k["keyword"] for k in keywords_info]
        theme_name = generate_theme(keywords)
        pmax_themes[group_name] = {
            "theme_name": theme_name,
            "keywords": keywords,
            "ad_copy_suggestions": []  # Extend later with LLM generation if needed
        }
        print(f"Generated theme for {group_name}: {theme_name}")
    
    with open(OUTPUT_THEMES_PATH, "w") as f:
        json.dump(pmax_themes, f, indent=2)
    print(f"PMax campaign themes saved to {OUTPUT_THEMES_PATH}")

if __name__ == "__main__":
    main()
