# 👗 AI Stylist

### Rule-Based Outfit Recommendation Prototype

**AI Stylist** is a Python + Streamlit outfit recommendation prototype that generates clothing combinations based on a user's selected clothing item, mood, weather, and occasion.

The project was created as an early prototype for **BratzMuse AI**, a larger fashion-tech application that expands on the recommendation concepts explored here.

> **Note:** This repository represents the original prototype. The recommendation engine in this version is rule-based rather than machine-learning-driven.

---

## 🎯 Project Objective

The goal of AI Stylist was to experiment with the core idea behind a personalized digital styling experience before developing a larger application.

The prototype explores how contextual information such as:

- Clothing choice
- Mood
- Weather
- Occasion

can influence outfit recommendations.

Instead of using a trained machine-learning model, this version uses transparent rule-based logic to filter clothing options and generate appropriate outfit combinations.

This allowed the recommendation workflow and user experience to be explored before expanding the idea into **BratzMuse AI**.

---

## ✨ Features

### 👕 Clothing-Based Recommendations

Users begin by selecting a main clothing item such as:

- T-shirt
- Shirt
- Pullover
- Dress

The application then builds complete outfit combinations around the selected item.

---

### 🌦️ Weather-Aware Suggestions

Weather conditions influence the available outfit choices.

For example:

- Rainy or cold weather removes sandals from available footwear
- Cold and rainy conditions may add a coat
- Sunny conditions allow lighter footwear options

---

### 🎭 Mood-Aware Filtering

The selected mood influences which clothing combinations are considered appropriate.

Current options include:

- Casual
- Formal
- Sporty

For example, sporty selections prioritize sneakers while formal selections favor more formal footwear when available.

---

### 📅 Occasion-Based Recommendations

Users can select the context in which they plan to wear the outfit:

- Work
- Casual
- Sport
- Party

The recommendation logic combines occasion information with mood and weather when filtering available outfit options.

---

### 🎲 Multiple Outfit Suggestions

Instead of returning only one result, the application attempts to generate several unique outfit combinations.

This allows the user to compare different recommendations rather than receiving a single fixed answer.

---

### ❤️ Favorite Outfit Selection

After recommendations are generated, users can select their favorite outfit directly through the Streamlit interface.

---

### 🎨 Basic Color Suggestions

The project also includes supporting logic for returning predefined color suggestions for different clothing categories.

---

## 🧠 How It Works

AI Stylist uses a rule-based recommendation pipeline.

```text
User Input
    ↓
Main Clothing Item
    ↓
Mood
    ↓
Weather
    ↓
Occasion
    ↓
Rule-Based Filtering
    ↓
Outfit Combination Generation
    ↓
Multiple Recommendations
    ↓
Favorite Selection
```

The application begins with predefined clothing combinations and applies contextual filtering before generating recommendations.

---

## 🔬 Recommendation Logic

The main application stores clothing possibilities in structured Python dictionaries.

A simplified example:

```python
rules = {
    "T-shirt": {
        "top": ["T-shirt"],
        "bottom": ["Trousers", "Denim"],
        "shoes": ["Sneaker", "Sandal"],
        "bag": ["Bag"],
        "coat": ["Coat"]
    }
}
```

These options are then filtered according to the user's selections.

For example:

```text
Mood = Sporty
      ↓
Prefer Sneakers

Occasion = Work
      ↓
Prefer Formal Options

Weather = Rainy
      ↓
Remove Sandals

Weather = Cold
      ↓
Potentially Add Coat
```

If contextual filtering removes every available footwear option, the system falls back to the original choices so that a recommendation can still be generated.

---

## 🏗️ Application Flow

```text
                 ┌─────────────────────┐
                 │    User Selection   │
                 └──────────┬──────────┘
                            ↓
                 ┌─────────────────────┐
                 │   Clothing Rules    │
                 └──────────┬──────────┘
                            ↓
          ┌─────────────────┼─────────────────┐
          ↓                 ↓                 ↓
        Mood             Weather          Occasion
          │                 │                 │
          └─────────────────┼─────────────────┘
                            ↓
                 ┌─────────────────────┐
                 │ Context Filtering   │
                 └──────────┬──────────┘
                            ↓
                 ┌─────────────────────┐
                 │ Outfit Generation   │
                 └──────────┬──────────┘
                            ↓
                 ┌─────────────────────┐
                 │ Recommendations     │
                 └──────────┬──────────┘
                            ↓
                 ┌─────────────────────┐
                 │ Favorite Selection  │
                 └─────────────────────┘
```

---

## 🛠️ Tech Stack

| Area | Technology |
| --- | --- |
| Language | Python |
| Interface | Streamlit |
| Recommendation Approach | Rule-Based Filtering |
| Data Structures | Python Dictionaries / Lists |
| Recommendation Generation | Python Standard Library |
| UI Framework | Streamlit |

---

## 📁 Project Structure

```text
AI-Stylist/
│
├── src/
│   ├── app.py
│   ├── stylist.py
│   └── analyze.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

### `app.py`

Contains the Streamlit interface and main recommendation workflow.

It handles:

- User selections
- Outfit rules
- Context-based shoe filtering
- Outfit generation
- Favorite selection

### `stylist.py`

Contains additional reusable outfit recommendation logic and predefined clothing combinations.

### `analyze.py`

Contains supporting logic for predefined clothing color suggestions.

---

## 🧪 Example

A user might select:

```text
Main Item: T-shirt
Mood: Casual
Weather: Sunny
Occasion: Casual
```

The application uses those selections to generate possible outfit combinations.

Example output:

```text
Outfit 1:
T-shirt + Denim + Sneaker + Bag

Outfit 2:
T-shirt + Trousers + Sandal + Bag
```

The exact recommendations can vary because the application randomly selects from valid clothing combinations after applying its rules.

---

## 💡 What I Learned

Building AI Stylist gave me practical experience with:

- Python application development
- Streamlit interfaces
- Rule-based recommendation systems
- Context-aware filtering
- Dictionary-based data structures
- Reusable Python functions
- Randomized recommendation generation
- User-driven application workflows
- Separating application logic across multiple source files

More importantly, the prototype helped me explore how a fashion recommendation experience could work before expanding the concept into a larger application.

---

## 🧪 Project Status

**Status: Prototype — Foundation for BratzMuse AI**

AI Stylist represents the first implementation of the idea that eventually developed into **BratzMuse AI**.

This repository focuses specifically on validating the basic recommendation workflow:

```text
AI Stylist Prototype
        ↓
Rule-Based Outfit Logic
        ↓
Mood / Weather / Occasion Context
        ↓
Recommendation Workflow
        ↓
Concept Validation
        ↓
BratzMuse AI
```

Rather than continuing to expand this prototype into a separate application, the broader development of the concept is being incorporated into **BratzMuse AI**.

---

## 🌱 From Prototype to BratzMuse AI

AI Stylist started with a relatively simple question:

> **Can an application generate outfit suggestions using both clothing preferences and contextual information?**

The prototype provided a way to experiment with that idea using straightforward and explainable Python logic.

It established several of the concepts behind the larger project:

- Personalized styling
- Context-aware recommendations
- Interactive fashion technology
- User-driven outfit generation
- Combining software development with fashion-focused experiences

These experiments became part of the foundation for **BratzMuse AI**, which expands the original concept into a more complete fashion-tech application.

---

## 👩‍💻 Built By

**Hritika Sharma**

Computer Science Graduate · AI & Data Developer

[Portfolio](https://portfolio-pink-ten-96.vercel.app/) · [LinkedIn](https://www.linkedin.com/in/hritikasharma2002/)

---

## ⭐ About the Project

AI Stylist represents an early stage of experimentation with **Python, recommendation logic, and fashion technology**.

It is intentionally preserved as a prototype because it shows where the larger BratzMuse AI concept began and how the idea evolved from a simple recommendation workflow into a more ambitious project.
