# Skills Bridge for CUNY

A web app that shows in-demand skills from NYC government job postings, recommends a path,
points to free resources and shows matching jobs.

Team: The Outliers. Track: Data Science. Theme: Accessible Education.

## Run
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Optional AI: copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and add your key.

## Superadmin
Set `ADMIN_USERNAME` and `ADMIN_PASSWORD` (long and unique) in Streamlit Secrets, then open `/Login`,
for example `http://localhost:8501/Login`. With either one missing, nobody can sign in. Check each official
page, save, download `resources.csv`, replace `data/resources.csv` with it and commit.

## Data
[Jobs NYC Postings](https://data.cityofnewyork.us/City-Government/Jobs-NYC-Postings/kpav-sd4t/about_data),
live with a saved backup in `data/nyc_jobs.csv`.

## Method
60% skill overlap + 40% TF-IDF cosine similarity. For career paths, the 40% part comes from a
Logistic Regression classifier trained on the saved NYC postings. The score is not the chance of
being hired.
`python notebooks/skill_analysis.py` rebuilds `skills.csv` and `paths.csv`.

## Limitations
Government jobs only; keyword matching can miss or over-match; few postings target students.

## Links
- App: TO ADD
- Google Sites: TO ADD

## To replace before submitting
- Verify rows in `data/resources.csv` (fill `last_verified`); sample rows then disappear.
