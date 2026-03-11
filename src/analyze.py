import random

def get_trend_colors(item_choice):
    COLORS = {
        "T-shirt": ["#FF0000", "#00FF00", "#0000FF"],
        "Shirt": ["#FFFF00", "#FF00FF", "#00FFFF"],
        "Dress": ["#FFC0CB", "#800080", "#FFA500"],
        "Top": ["#FFD700", "#ADFF2F", "#FF69B4"],
        "Jacket": ["#A52A2A", "#808080", "#000000"]
    }
    return COLORS.get(item_choice, ["#FFFFFF", "#AAAAAA", "#555555"])