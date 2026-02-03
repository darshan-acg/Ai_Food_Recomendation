import pandas as pd
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer

df = pd.read_csv("data/recipes.csv")

df = df.dropna(subset=["Title", "Ingredients_Text", "Cuisine", "Dish_Type"])

tfidf = TfidfVectorizer(
    stop_words="english",
    ngram_range=(1,2),
    max_features=7000
)

tfidf_matrix = tfidf.fit_transform(df["Ingredients_Text"])

joblib.dump(tfidf, "tfidf_model.pkl")
joblib.dump(tfidf_matrix, "tfidf_matrix.pkl")
joblib.dump(df, "recipes_data.pkl")

print("Model trained successfully")
