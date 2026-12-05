# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Local, explainable skill matching. No AI service is used for scores."""
import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

OVERLAP_WEIGHT = 0.6
SIMILARITY_WEIGHT = 0.4
SCORE_NOTE = "This score shows similarity. It is not the chance of being hired."
NO_SCORE = "Not enough information"


def extract_skills(text, skills_table):
    return [row.skill for row in skills_table.itertuples()
            if re.search(row.pattern, text, re.IGNORECASE)]


def text_similarities(profile_text, documents):
    """Cosine similarity between the profile and each document."""
    documents = list(documents)
    if not documents:
        return []
    try:
        matrix = TfidfVectorizer(stop_words="english").fit_transform([profile_text] + documents)
    except ValueError:  # empty vocabulary
        return [0.0] * len(documents)
    return cosine_similarity(matrix[0], matrix[1:])[0].tolist()


def score_match(have, required, similarity):
    """Score from 0 to 100, or None when no required skills are known."""
    matched = [skill for skill in required if skill in have]
    missing = [skill for skill in required if skill not in have]
    score = None
    if required:
        overlap = len(matched) / len(required)
        score = round(100 * (OVERLAP_WEIGHT * overlap + SIMILARITY_WEIGHT * similarity))
    return {"score": score, "matched": matched, "missing": missing}


def profile_text(profile):
    return " ".join([profile["major"], *profile["interests"], *profile["skills"]]).strip()


def rank(profile, names, required_lists, documents, similarities=None):
    """Score every item and sort best first; unscored items go last."""
    if similarities is None:
        similarities = text_similarities(profile_text(profile), documents)
    results = [{"name": name, **score_match(profile["skills"], required, similarity)}
               for name, required, similarity in zip(names, required_lists, similarities)]
    return sorted(results, key=lambda r: (r["score"] is None, -(r["score"] or 0), str(r["name"])))


def recommend_paths(profile, paths, top=3, fit=None):
    """fit is {path: 0 to 1} from the trained model; it replaces text similarity."""
    required = [value.split(";") for value in paths["required_skills"]]
    documents = [f"{row.description} {row.interests} {row.required_skills}".replace(";", " ")
                 for row in paths.itertuples()]
    similarities = None if fit is None else [fit.get(name, 0.0) for name in paths["path"]]
    return rank(profile, paths["path"], required, documents, similarities)[:top]
