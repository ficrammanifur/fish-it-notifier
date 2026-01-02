from core.discord import send_embed
from core.alarm import play_alarm
from core.ai import analyze

print("TEST MODE")

ai_text = analyze("Golden Tuna", "legendary")
send_embed("Golden Tuna", "legendary", ai_text)
play_alarm()
