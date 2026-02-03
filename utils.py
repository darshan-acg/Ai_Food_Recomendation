import joblib

def load_assets():
    tfidf = joblib.load("tfidf_model.pkl")
    tfidf_matrix = joblib.load("tfidf_matrix.pkl")
    recipes = joblib.load("recipes_data.pkl")
    return tfidf, tfidf_matrix, recipes
