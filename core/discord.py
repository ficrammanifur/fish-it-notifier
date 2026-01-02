import requests
from config.config import WEBHOOK_URL, RARITY_COLOR

def send_embed(fish, rarity, ai_comment):
    embed = {
        "title": "🎣 Fish It Catch",
        "color": RARITY_COLOR.get(rarity, 0x2ecc71),
        "fields": [
            {"name": "🐟 Ikan", "value": fish, "inline": True},
            {"name": "⭐ Rarity", "value": rarity.upper(), "inline": True},
            {"name": "🧠 AI Insight", "value": ai_comment, "inline": False}
        ],
        "footer": {"text": "Fish It Roblox • Ubuntu OCR"}
    }

    requests.post(WEBHOOK_URL, json={"embeds": [embed]})
