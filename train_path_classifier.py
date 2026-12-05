# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Experiment: can a model predict a posting's career path from its text?

Run from the project folder: python notebooks/train_path_classifier.py
It only prints results. The app trains the same model in src/model.py.

Labels come from the posting's Job Category. The mapping below is written by hand
and needs the owner's approval. Postings that match no path, or more than one,
are left out.
"""
import sys
from pathlib import Path

import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix, f1_score
from sklearn.model_selection import StratifiedGroupKFold, cross_val_predict
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import make_pipeline

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from src import data, model  # noqa: E402  (needs the project folder on the path)


def load_examples():
    jobs = data.clean_jobs(data.read_jobs_csv(data.DATA_DIR / "nyc_jobs.csv"))
    return model.training_examples(jobs)


def main():
    jobs = load_examples()
    text, labels = jobs["text"], jobs["path"]
    # Postings sharing a title stay in the same fold, so near-copies cannot inflate the score.
    groups = jobs["Business Title"].str.lower().str.strip()
    folds = StratifiedGroupKFold(n_splits=5, shuffle=True, random_state=42)
    models = {
        "Baseline (most common path)": DummyClassifier(strategy="most_frequent"),
        "Naive Bayes": make_pipeline(model.build_model()[0], MultinomialNB(alpha=0.1)),
        "Logistic Regression": model.build_model(),
    }
    print(f"{len(jobs)} labelled postings\n{labels.value_counts().to_string()}\n")
    predictions = {}
    for name, estimator in models.items():
        predicted = cross_val_predict(estimator, text, labels, groups=groups, cv=folds)
        predictions[name] = predicted
        print(f"{name}: accuracy {accuracy_score(labels, predicted):.1%}, "
              f"macro F1 {f1_score(labels, predicted, average='macro'):.1%}")

    best = predictions["Logistic Regression"]
    names = sorted(labels.unique())
    print("\nLogistic Regression by path")
    print(classification_report(labels, best, digits=2))
    print("Confusion matrix (rows: true path, columns: predicted)")
    print(pd.DataFrame(confusion_matrix(labels, best, labels=names), index=names,
                       columns=[name.split()[0].strip(",") for name in names]).to_string())


if __name__ == "__main__":
    sys.exit(main())
