import re

def parse_fish(text: str):
    lines = [l.strip() for l in text.splitlines() if l.strip()]

    fish_name = None
    rarity = "unknown"

    for line in lines:
        # Fish name
        if "(" in line and "kg" in line:
            fish_name = re.sub(r"\(.*?\)", "", line).strip()

        # Rarity dari chance
        if "in" in line:
            nums = re.findall(r"\d+", line)
            if nums:
                chance = int(nums[0])
                if chance <= 100:
                    rarity = "legendary"
                elif chance <= 300:
                    rarity = "epic"
                elif chance <= 800:
                    rarity = "rare"
                else:
                    rarity = "common"

    return fish_name, rarity
