import os
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_ad_copy(theme_name, keywords, max_ads=3):
    prompt = f"""
Generate {max_ads} unique Google Search Ad headlines and descriptions for the campaign theme: "{theme_name}". 
Make sure the ads are engaging and relevant to the following keywords:
{', '.join(keywords[:10])}

Format:
Headline 1: <text>
Headline 2: <text>
Description: <text>

Separate each ad by a blank line.
"""
    response = openai.Completion.create(
        engine="text-davinci-003",
        prompt=prompt,
        max_tokens=250,
        temperature=0.7,
        n=1,
        stop=None,
    )
    return response.choices[0].text.strip()

if __name__ == "__main__":
    theme_name = "Post-Workout Recovery Drinks"
    keywords = ["post workout drinks", "protein recovery shake", "best recovery supplement", "muscle recovery drink"]
    ad_copy = generate_ad_copy(theme_name, keywords)
    print(ad_copy)
