import re

RARITY_TABLE = {
    300: "legendary",
    150: "epic",
    50: "rare",
    10: "uncommon",
    2: "common"
}

def clean_line(line: str) -> str:
    line = line.lower()
    line = line.replace("'", ".")
    line = re.sub(r"[^a-z0-9.\s]", " ", line)
    line = re.sub(r"\s+", " ", line)
    return line.strip()


def parse_fish(text: str):
    if not text:
        return None, "unknown"

    lines = [clean_line(l) for l in text.splitlines() if l.strip()]

    rarity = "unknown"
    fish_name = None

    # ===== RARITY =====
    for l in lines:
        r = re.search(r"1 in (\d+)", l)
        if r:
            rarity = RARITY_TABLE.get(int(r.group(1)), "legendary")

    # ===== FISH NAME (BARIS YANG ADA KG) =====
    for l in lines:
        if "kg" in l:
            # ambil teks sebelum berat
            l = re.sub(r"\(.*?kg.*?\)", "", l)
            l = re.sub(r"\d+(\.\d+)?\s*kg", "", l)

            # buang kata sampah
            l = re.sub(r"\b(you|got|caught|in)\b", "", l)

            fish_name = l.title().strip()
            break

    if not fish_name or len(fish_name) < 4:
        fish_name = None

    return fish_name, rarity
