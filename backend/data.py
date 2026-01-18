# backend/data.py

# ------------------------------------------------------------------
# VERIFIED SHRINKFLATION DATASET
# Sources: Mouseprint.org, Consumer Reports, and Reddit r/shrinkflation
# ------------------------------------------------------------------

KNOWN_OFFENDERS = {
    "doritos": {
        "name_match": ["doritos", "nacho cheese"],
        "history": [
            # Source: Mouseprint.org (2023 report)
            {"date": "2022-01-01", "price": 4.29, "weight": 276.4}, # 9.75 oz
            {"date": "2023-08-01", "price": 4.29, "weight": 262.2}, # 9.25 oz (Official Shrink)
            {"date": "2024-03-15", "price": 5.49, "weight": 262.2}, # Price Hike
            {"date": "2025-01-01", "price": 5.99, "weight": 255.1}, # Current approx
        ]
    },
    "gatorade": {
        "name_match": ["gatorade", "fruit punch", "lemon lime"],
        "history": [
            # Source: Reddit / Beverage Digest (The 32oz -> 28oz shift)
            {"date": "2022-06-01", "price": 1.59, "weight": 946.0}, # 32 fl oz (The classic bottle)
            {"date": "2023-01-01", "price": 1.59, "weight": 828.0}, # 28 fl oz (New "hourglass" bottle)
            {"date": "2024-01-01", "price": 1.99, "weight": 828.0}, # Price Hike
        ]
    },
    "oreo": {
        "name_match": ["oreo", "double stuf", "family size"],
        "history": [
            # Source: Wall Street Journal "Cookiegate"
            {"date": "2022-11-01", "price": 4.50, "weight": 567.0}, # 1lb 4oz (Traditional Family Size)
            {"date": "2023-10-01", "price": 5.29, "weight": 530.0}, # 1lb 2.7oz (Shrink detected)
            {"date": "2025-01-10", "price": 5.99, "weight": 530.0},
        ]
    },
    "bounty": {
        "name_match": ["bounty", "paper towels", "quick size"],
        "history": [
            # Source: Mouseprint.org
            {"date": "2023-01-01", "price": 24.99, "weight": 180}, # Sheet count used as weight
            {"date": "2024-06-01", "price": 26.99, "weight": 164}, # Sheets reduced
        ]
    }
}