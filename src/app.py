import streamlit as st
import random

st.title("👗 AI Stylist")
st.write("Get personalized outfit recommendations based on your mood, weather, and item choice!")

# User inputs
item_choice = st.selectbox("What main item do you want to wear today?", ["T-shirt", "Shirt", "Pullover", "Dress"])
mood = st.selectbox("What's your mood?", ["Casual", "Formal", "Sporty"])
weather = st.selectbox("How's the weather?", ["Sunny", "Rainy", "Cold"])
occasion = st.selectbox("Occasion?", ["Work", "Casual", "Sport", "Party"])

# Outfit rules for main items
rules = {
    "T-shirt": {"top": ["T-shirt"], "bottom": ["Trousers", "Denim"], "shoes": ["Sneaker", "Sandal"], "bag": ["Bag"], "coat": ["Coat"]},
    "Shirt": {"top": ["Shirt"], "bottom": ["Trousers", "Denim"], "shoes": ["Ankle boot", "Sandal"], "bag": ["Bag"], "coat": ["Coat"]},
    "Pullover": {"top": ["Pullover"], "bottom": ["Trousers"], "shoes": ["Sneaker"], "bag": ["Bag"], "coat": ["Coat"]},
    "Dress": {"top": ["Dress"], "bottom": [], "shoes": ["Sandal", "Ankle boot"], "bag": ["Bag"], "coat": ["Coat"]}
}

# Dynamic filtering based on mood/occasion/weather
def filter_shoes(shoes, item, mood, occasion, weather):
    allowed = shoes.copy()
    if item == "Dress" and occasion == "Work":
        allowed = [s for s in allowed if s in ["Sandal", "Ankle boot"]]
    elif mood == "Formal" or occasion == "Work":
        allowed = [s for s in allowed if s in ["Ankle boot"]]
    elif mood == "Sporty" or occasion == "Sport":
        allowed = [s for s in allowed if s in ["Sneaker"]]
    elif mood == "Casual":
        allowed = [s for s in allowed if s in ["Sneaker", "Sandal"]]
    if weather in ["Rainy", "Cold"]:
        allowed = [s for s in allowed if s != "Sandal"]
    if not allowed:
        allowed = shoes
    return allowed

def generate_outfits(item_choice, mood, occasion, weather):
    rule = rules[item_choice]
    outfits = []
    attempts = 0
    while len(outfits) < 5 and attempts < 20:
        outfit = []
        outfit += [random.choice(rule["top"])]
        if rule.get("bottom"):
            outfit += [random.choice(rule["bottom"])]
        # Coat if cold or rainy
        if rule.get("coat") and weather in ["Cold", "Rainy"] and random.random() < 0.7:
            outfit += [random.choice(rule["coat"])]
        outfit += [random.choice(filter_shoes(rule["shoes"], item_choice, mood, occasion, weather))]
        outfit += [random.choice(rule["bag"])]
        # Ensure uniqueness
        if outfit not in outfits:
            outfits.append(outfit)
        attempts += 1
    return outfits

outfits = generate_outfits(item_choice, mood, occasion, weather)

st.write("### Your Outfit Recommendations:")
for i, outfit in enumerate(outfits, 1):
    st.write(f"**Outfit {i}:** {', '.join(outfit)}")

# Favorite selection
favorite = st.selectbox("Pick your favorite outfit:", list(range(1, len(outfits)+1)))
st.write(f"🎉 You selected **Outfit {favorite}** as your favorite!")