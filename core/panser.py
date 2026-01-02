def parse_catch(text):
    lines = text.split("\n")
    for line in lines:
        if "you caught" in line.lower():
            fish = line.lower().replace("you caught", "").strip()
            rarity = "common"

            for r in ["rare", "epic", "legendary", "mythic"]:
                if r in line.lower():
                    rarity = r

            return fish.title(), rarity

    return None, None
