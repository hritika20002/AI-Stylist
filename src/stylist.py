import random
MEN_OUTFITS = {
    "T-shirt": ["T-shirt + Jeans + Sneakers", "T-shirt + Shorts + Sneakers", "Shirt + Chinos + Loafers"],
    "Shirt": ["Shirt + Jeans + Sneakers", "Shirt + Chinos + Formal Shoes"],
    "Jacket": ["Jacket + Jeans + Boots", "Jacket + Trousers + Sneakers"]
}

WOMEN_OUTFITS = {
    "Dress": ["Dress + Sandals", "Dress + Heels", "Dress + Flats"],
    "Top": ["Top + Skirt + Heels", "Top + Jeans + Sneakers", "Top + Trousers + Flats"],
    "Jacket": ["Jacket + Jeans + Boots", "Jacket + Dress + Heels"]
}

def recommend_outfit(gender, item_choice, mood="casual", weather="sunny"):
    """
    Returns 5 outfit recommendations based on gender and choice.
    Mood and weather are currently placeholders for future enhancements.
    """
    if gender.lower() == "male":
        options = MEN_OUTFITS.get(item_choice, MEN_OUTFITS["T-shirt"])
    else:
        options = WOMEN_OUTFITS.get(item_choice, WOMEN_OUTFITS["Top"])

    recommendations = random.sample(options * 2, k=min(5, len(options)*2))
    return recommendations