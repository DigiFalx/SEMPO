import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def generate_caption(brand, topic, platform="instagram"):
    prompt = f"Write 3 {platform} captions for {brand} about {topic} with 3 trending hashtags."
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()

def generate_content_calendar(brand, niche, days=30):
    prompt = f"Create a {days}-day content calendar for {brand} in {niche}. Include Day, Idea, Caption, Hashtags."
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()
