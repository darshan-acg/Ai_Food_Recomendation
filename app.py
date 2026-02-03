from flask import Flask, render_template, request, jsonify
from sklearn.metrics.pairwise import cosine_similarity
from utils import load_assets
import numpy as np

app = Flask(__name__)

tfidf, tfidf_matrix, recipes = load_assets()

# 🔐 Ensure Ingredients column exists
if "Ingredients" not in recipes.columns:
    print("WARNING: Ingredients column not found. Available columns:")
    print(recipes.columns.tolist())
    recipes["Ingredients"] = ""

@app.route("/")
def home():
    cuisines = sorted(recipes["Cuisine"].dropna().unique().tolist())
    return render_template("index.html", cuisines=cuisines)

@app.route("/recommend", methods=["POST"])
def recommend():
    try:
        data = request.get_json(force=True)

        ingredients = data.get("ingredients", "").lower().strip()
        cuisine = data.get("cuisine", "All")
        top_n = int(data.get("top_n", 5))

        if not ingredients:
            return jsonify([])

        # TF-IDF similarity
        query_vec = tfidf.transform([ingredients])
        similarity = cosine_similarity(query_vec, tfidf_matrix).flatten()

        # Ingredient overlap boost
        input_set = set(ingredients.replace(",", " ").split())
        overlap_scores = []

        for ing in recipes["Ingredients"].fillna(""):
            recipe_set = set(str(ing).lower().replace(",", " ").split())
            overlap_scores.append(len(input_set & recipe_set))

        recipes["score"] = similarity + (0.25 * np.array(overlap_scores))

        filtered = recipes if cuisine == "All" else recipes[recipes["Cuisine"] == cuisine]
        top = filtered.sort_values("score", ascending=False).head(top_n)

        results = []
        for _, row in top.iterrows():
            results.append({
                "Title": row.get("Title", ""),
                "Dish_Type": row.get("Dish_Type", "Unknown"),
                "Cuisine": row.get("Cuisine", ""),
                "Ingredients": row.get("Ingredients", ""),
                "Score": round(float(row["score"]), 3)
            })

        return jsonify(results)

    except Exception as e:
        print("SERVER ERROR:", e)
        return jsonify([]), 500

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
