# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Loading and cleaning for job postings and the project CSV files."""
import hmac
import io
import urllib.request
from datetime import date, datetime
from pathlib import Path

import pandas as pd
import streamlit as st

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
LIVE_URL = "https://data.cityofnewyork.us/api/views/kpav-sd4t/rows.csv?accessType=DOWNLOAD"
SKILL_TEXT_COLUMNS = ["Job Description", "Minimum Qual Requirements", "Preferred Skills"]
REQUIRED_COLUMNS = SKILL_TEXT_COLUMNS + [
    "Job ID", "Agency", "Posting Type", "Business Title", "Career Level",
    "Salary Range From", "Salary Range To", "Salary Frequency", "To Apply",
    "Work Location", "Posting Date", "Post Until",
]
EARLY_LEVELS = ["Student", "Entry-Level"]
MISSING = "Not provided"


def read_jobs_csv(source):
    jobs = pd.read_csv(source, dtype=str)
    absent = [column for column in REQUIRED_COLUMNS if column not in jobs.columns]
    if absent or jobs.empty:
        raise ValueError(f"Unexpected job data. Missing columns: {absent}")
    return jobs


def clean_jobs(raw):
    """One clean row per Job ID. Blanks are filled only after merging."""
    jobs = raw.copy()
    for column in jobs.columns:
        jobs[column] = (jobs[column].str.replace("�", " ", regex=False)
                        .str.replace(r"[ \t\xa0]+", " ", regex=True)
                        .str.strip().replace("", pd.NA))
    jobs["Posting Date"] = pd.to_datetime(jobs["Posting Date"], format="%m/%d/%Y", errors="coerce")
    jobs["Post Until"] = pd.to_datetime(jobs["Post Until"], format="%d-%b-%Y", errors="coerce")
    for column in ["Salary Range From", "Salary Range To"]:
        jobs[column] = pd.to_numeric(jobs[column], errors="coerce")
    jobs["Salary Range From"] = jobs["Salary Range From"].mask(jobs["Salary Range From"] == 0)
    jobs = merge_duplicates(jobs.drop_duplicates())
    text_columns = jobs.select_dtypes(include=["object", "string"]).columns
    jobs[text_columns] = jobs[text_columns].fillna(MISSING)
    return jobs


def merge_duplicates(jobs):
    """Keep the External row of each Job ID and fill its blank text from the others."""
    ordered = jobs.assign(_rank=(jobs["Posting Type"] != "External").astype(int))
    ordered = ordered.sort_values(["Job ID", "_rank"], kind="stable").drop(columns="_rank")
    kept = ordered.drop_duplicates("Job ID").set_index("Job ID")
    # Dates stay with the kept row so internal and external deadlines never mix.
    filled = ordered.groupby("Job ID").first()
    for column in kept.columns.difference(["Posting Date", "Post Until", "Posting Type"]):
        kept[column] = kept[column].fillna(filled[column])
    return kept.reset_index()


def available_levels(jobs, order):
    """Levels that have postings: "All levels", then career order, then any unknown ones."""
    present = set(jobs["Career Level"])
    known = [level for level in order if level == "All levels" or level in present]
    return known + sorted(present - set(order))


def skill_demand(jobs, level="All levels"):
    """Return (Skill, Postings, Percent table, number of postings) for one career level."""
    if level != "All levels":
        jobs = jobs[jobs["Career Level"] == level]
    total = len(jobs)
    counts = jobs["skills"].explode().dropna().value_counts()
    table = pd.DataFrame({"Skill": counts.index, "Postings": counts.values})
    table["Percent"] = (100 * table["Postings"] / max(total, 1)).round().astype(int)
    table = table.sort_values(["Postings", "Skill"], ascending=[False, True])
    return table.reset_index(drop=True), total


def job_board_filter(jobs, today=None):
    """Student and entry-level, external, not closed. A blank closing date is kept."""
    today = pd.Timestamp(today or date.today())
    still_open = jobs["Post Until"].isna() | (jobs["Post Until"] >= today)
    return jobs[jobs["Career Level"].isin(EARLY_LEVELS)
                & (jobs["Posting Type"] == "External") & still_open]


def job_categories(jobs):
    """Sorted unique non-missing Job Category values."""
    if "Job Category" not in jobs:
        return []
    return sorted(set(jobs["Job Category"]) - {MISSING})


def filter_jobs(jobs, query="", level="Student & Entry-Level", category="All Categories"):
    """Search, level and category filters, soonest closing date first (blank dates last).
    Apply after job_board_filter()."""
    shown = jobs
    if level in EARLY_LEVELS:
        shown = shown[shown["Career Level"] == level]
    if category != "All Categories":
        shown = shown[shown["Job Category"] == category]
    if query.strip():
        columns = [c for c in ["Business Title", "Agency", "Job Category"] if c in shown]
        text = [" ".join([*map(str, row), *skills]) for row, skills
                in zip(shown[columns].values, shown["skills"])]
        found = pd.Series(text, index=shown.index, dtype=str).str.contains(
            query.strip(), case=False, regex=False)
        shown = shown[found.astype(bool)]
    return shown.sort_values(["Post Until", "Business Title"], na_position="last")


def format_salary(low, high, frequency):
    """Annual without cents, hourly and daily with their unit. Never converts."""
    if pd.isna(low) or pd.isna(high):
        return MISSING
    unit = {"Hourly": " / hour", "Daily": " / day"}.get(frequency, "")
    digits = 2 if unit else 0
    first, last = f"${low:,.{digits}f}", f"${high:,.{digits}f}"
    return (first if first == last else f"{first} \u2013 {last}") + unit


def format_closing(value):
    if pd.isna(value):
        return "Open until filled"
    return f"{value:%b} {value.day}, {value.year}"


@st.cache_data(ttl=86400, show_spinner="Loading NYC job postings...")
def load_jobs():
    """Return (clean jobs, source label, date text). Live first, snapshot on failure."""
    try:
        with urllib.request.urlopen(LIVE_URL, timeout=30) as response:
            raw = read_jobs_csv(io.BytesIO(response.read()))
        source, when = "Live NYC Open Data", date.today()
    except Exception:  # any live failure must fall back to the saved file
        path = DATA_DIR / "nyc_jobs.csv"
        raw = read_jobs_csv(path)
        source, when = "Saved snapshot", datetime.fromtimestamp(path.stat().st_mtime).date()
        snapshot_dates = pd.to_datetime(raw["Process Date"], errors="coerce") if "Process Date" in raw else None
        if snapshot_dates is not None and snapshot_dates.notna().any():
            when = snapshot_dates.max().date()
    return clean_jobs(raw), source, f"{when:%B %d, %Y}"


def read_table(name):
    return pd.read_csv(DATA_DIR / name, dtype=str).fillna("")


def verified_only(resources):
    return resources[(resources["official_link"].str.startswith("http"))
                     & (resources["last_verified"].str.strip() != "")]


RESOURCE_COLUMNS = ["name", "type", "skills", "cost", "certificate", "eligibility", "college",
                    "official_link", "last_verified"]


def check_login(username, password, expected_user, expected_password):
    """True only for the superadmin pair. Always False if either one is not set."""
    if not expected_user or not expected_password:
        return False
    user_ok = hmac.compare_digest(username.encode(), expected_user.encode())
    password_ok = hmac.compare_digest(password.encode(), expected_password.encode())
    return user_ok and password_ok


def verify_problems(row):
    """Reasons a resource cannot be given a verified date. Empty list means it can."""
    problems = []
    if not row["official_link"].strip().startswith("http"):
        problems.append("official_link must start with http")
    for column in RESOURCE_COLUMNS[:-1]:
        value = row[column].strip()
        if "TO CONFIRM" in value.upper():
            problems.append(f"{column} still says TO CONFIRM")
        elif not value and column not in ("skills", "official_link"):
            problems.append(f"{column} is empty")
    return problems


def update_resource(table, index, values, verified, today=None):
    """Return (copy with one row changed, problems). The date is set only with no problems."""
    updated = table.copy()
    for column, value in values.items():
        updated.loc[index, column] = value.strip()
    problems = verify_problems(updated.loc[index])
    dated = verified and not problems
    updated.loc[index, "last_verified"] = (today or date.today()).isoformat() if dated else ""
    return updated, problems


def resources_csv(table):
    return table[RESOURCE_COLUMNS].to_csv(index=False, lineterminator="\n")


def save_resources(table, path=None):
    """Write the table to data/resources.csv. Returns False if the file cannot be written."""
    path = path or DATA_DIR / "resources.csv"
    try:
        temporary = path.with_suffix(".tmp")
        temporary.write_text(resources_csv(table), encoding="utf-8", newline="")
        temporary.replace(path)  # never leaves a half-written file
    except OSError:
        return False
    return True


RESOURCE_GROUPS = {
    "Tools": {"Software", "Software bundle"},
    # Virtual experience under Courses: TO CONFIRM
    "Courses": {"Course", "Courses", "Training", "Tutorial", "Tutorials", "Workshop",
                "Virtual experience"},
}
CERTIFICATE_NO = {"", "no", "no (sample)"}


def has_certificate(value):
    """True only when a certificate or credential is stated and nothing is TO CONFIRM."""
    text = value.strip()
    return text.lower() not in CERTIFICATE_NO and "TO CONFIRM" not in text


def filter_resources(resources, query="", groups=("Tools", "Courses", "Certificates"), skills=()):
    """Apply search, group toggles and the skill filter, then sort."""
    shown = resources
    if query.strip():
        text = shown[["name", "type", "skills", "eligibility", "college"]].agg(" ".join, axis=1)
        shown = shown[text.str.contains(query.strip(), case=False, regex=False)]
    types = set().union(*(RESOURCE_GROUPS.get(group, set()) for group in groups))
    keep = shown["type"].isin(types)
    if "Certificates" in groups:
        keep = keep | shown["certificate"].map(has_certificate).astype(bool)
    shown = shown[keep]
    matches = shown["skills"].map(lambda v: len(set(v.split(";")) & set(skills))).astype(int)
    if skills:
        shown, matches = shown[matches > 0], matches[matches > 0]
    order = shown.assign(_matches=matches).sort_values(
        ["_matches", "last_verified", "name"], ascending=[False, False, True])
    return order.drop(columns="_matches")


def date_window(jobs, days):
    """(start, end) ending on the latest Posting Date. None days means all time."""
    end = jobs["Posting Date"].max()
    start = jobs["Posting Date"].min() if days is None else end - pd.Timedelta(days=days - 1)
    return start, end


def in_window(jobs, days):
    if days is None:
        return jobs
    start, end = date_window(jobs, days)
    return jobs[jobs["Posting Date"].between(start, end)]


def _previous_window(jobs, days):
    start, _ = date_window(jobs, days)
    earlier = start - pd.Timedelta(days=days)
    return jobs[(jobs["Posting Date"] >= earlier) & (jobs["Posting Date"] < start)]


def _trend(current, previous):
    return round(100 * (current - previous) / previous) if previous else None


def _job_counts(jobs):
    return {"postings": len(jobs), "open": len(job_board_filter(jobs)),
            "skills": int(jobs["skills"].map(len).sum())}


def admin_kpis(jobs, resources, days):
    """{key: (value, trend percent or None)}; resources is (total, verified).
    jobs may be None when job data is unavailable."""
    result = {"resources": (len(resources), len(verified_only(resources)))}
    if jobs is None:
        return result
    current = _job_counts(in_window(jobs, days))
    previous = {} if days is None else _job_counts(_previous_window(jobs, days))
    for key, value in current.items():
        result[key] = (value, _trend(value, previous.get(key)))
    return result


def postings_per_day(jobs, days):
    """Postings for every day in the window, days without any as 0."""
    start, end = date_window(jobs, days)
    counts = in_window(jobs, days)["Posting Date"].dt.normalize().value_counts()
    return counts.reindex(pd.date_range(start, end), fill_value=0)


def resources_by_type(resources):
    """group, count, percent. Training is matched first: "Courses" also lists its types."""
    training = {"Training", "Workshop", "Virtual experience"}
    groups = {"Tools": RESOURCE_GROUPS["Tools"],
              "Courses": RESOURCE_GROUPS["Courses"] - training,
              "Training": training}
    names = resources["type"].map(
        lambda kind: next((name for name, kinds in groups.items() if kind in kinds), "Other"))
    counts = names.value_counts().reindex([*groups, "Other"], fill_value=0)
    percent = (100 * counts / max(len(resources), 1)).round().astype(int)
    return pd.DataFrame({"group": counts.index, "count": counts.values, "percent": percent.values})


def data_health(jobs, resources, source, when, days):
    """[(icon, label, value, note, needs attention)] for the dashboard."""
    total, verified = len(resources), len(verified_only(resources))
    unknown = int(resources[RESOURCE_COLUMNS].apply(
        lambda column: column.str.upper().str.contains("TO CONFIRM")).sum().sum())
    rows = []
    if jobs is not None:
        saved = source.startswith("Saved")
        rows.append(("database", "Data source", "Saved copy" if saved else "Live", when, False))
    rows.append(("menu_book", "Resources verified", f"{verified} of {total}",
                 "needs review" if verified < total else "all verified", verified < total))
    rows.append(("warning", "Fields marked TO CONFIRM", f"{unknown:,}",
                 "needs review" if unknown else "none", unknown > 0))
    if jobs is not None:
        window = in_window(jobs, days)
        empty = int((window["skills"].map(len) == 0).sum())
        share = round(100 * empty / max(len(window), 1))
        rows.append(("work", "Postings without skills", f"{empty:,}", f"{share}% of range", False))
    return rows


def free_resources(resources, wanted_skills=()):
    """Resources whose cost says "Free", those teaching the wanted skills first."""
    cost = resources["cost"]
    free = resources[cost.str.contains(r"\bfree\b", case=False, regex=True)
                     & ~cost.str.contains("TO CONFIRM", case=False)]
    matches = free["skills"].map(lambda v: len(set(v.split(";")) & set(wanted_skills)))
    order = matches.sort_values(ascending=False, kind="stable").index
    return free.loc[order]


def split_internships(jobs):
    """(internships, other jobs): Student level, or "intern"/"internship" in the title."""
    titled = jobs["Business Title"].str.contains(r"\bintern(?:ship)?s?\b", case=False, regex=True)
    is_intern = (jobs["Career Level"] == "Student") | titled.astype(bool)
    return jobs[is_intern], jobs[~is_intern]


def load_resources():
    """Return (resources, is_sample). Samples show only while nothing is verified."""
    verified = verified_only(read_table("resources.csv"))
    if not verified.empty:
        return verified, False
    return read_table("resources_sample.csv"), True
