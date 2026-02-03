import pandas as pd
import ast

df = pd.read_csv("data/recipes.csv")

# Remove unwanted column
df = df.drop(columns=["Unnamed: 0"], errors="ignore")

# Convert list → text
def clean_ingredients(x):
    try:
        items = ast.literal_eval(x)
        return " ".join(items)
    except:
        return ""

df["Ingredients_Text"] = df["Cleaned_Ingredients"].apply(clean_ingredients)

# Add cuisine manually or by rules
df["Cuisine"] = "USA"   # change later
df["City"] = "Unknown"

# Keep only required columns
df = df[["Title", "Cuisine", "City", "Ingredients_Text"]]

df.to_csv("recipes_final.csv", index=False)

print("CSV cleaned successfully")
