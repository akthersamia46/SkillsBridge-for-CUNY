# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Career-path classifier trained on the saved NYC postings. Used by Find My Path.

Labels come from each posting's Job Category through the mapping below. Postings that
match no path, or more than one, are left out.
"""
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline

from src import data

CATEGORY_PATHS = {
    "Policy, Research & Analysis": "Data and Analytics",
    "Technology, Data & Innovation": "Software, IT and Cybersecurity",
    "Engineering, Architecture, & Planning": "Engineering and Architecture",
    "Health": "Public Health and Science",
    "Finance, Accounting, & Procurement": "Business, Finance and Project Management",
}


def path_for(category):
    """The one path a Job Category points to, or None when there is none or several."""
    found = {path for name, path in CATEGORY_PATHS.items() if name in str(category)}
    return found.pop() if len(found) == 1 else None


def training_examples(jobs):
    """Labelled postings with their text, from a clean jobs table."""
    examples = jobs.assign(path=jobs["Job Category"].map(path_for)).dropna(subset=["path"])
    text = examples[data.SKILL_TEXT_COLUMNS].replace(data.MISSING, "").agg(" ".join, axis=1)
    return examples.assign(text=text).drop_duplicates("text")


def build_model():
    return make_pipeline(
        TfidfVectorizer(stop_words="english", ngram_range=(1, 2), min_df=2, sublinear_tf=True),
        LogisticRegression(max_iter=2000, C=5, class_weight="balanced"))


@st.cache_resource(show_spinner="Training the career path model...")
def path_model():
    """Trained once per server start, on the saved file so results stay the same."""
    jobs = data.clean_jobs(data.read_jobs_csv(data.DATA_DIR / "nyc_jobs.csv"))
    examples = training_examples(jobs)
    return build_model().fit(examples["text"], examples["path"])


def path_probabilities(text):
    """{path: 0 to 1}, or None when the model knows no word in the text or cannot train."""
    try:
        model = path_model()
        if not model[0].transform([text]).nnz:
            return None
        return dict(zip(model.classes_, model.predict_proba([text])[0].tolist()))
    except Exception:  # Find My Path falls back to text similarity
        return None
