# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Open student and entry-level jobs with match scores."""
import streamlit as st

from src import data, matching, ui

ui.render_shell("Job Board")
ui.page_header(ui.JOBS_TITLE, ui.JOBS_SUBTITLE, wave=True)
jobs, source, when = ui.get_jobs()  # shows an error and stops when there is no data
jobs = data.job_board_filter(jobs).set_index("Job ID", drop=False)

query, level, category = ui.job_filter_bar(data.job_categories(jobs))
shown = data.filter_jobs(jobs, query, level, category)

profile = st.session_state.get("profile")
scored = bool(profile and matching.profile_text(profile))
if scored:
    # Score every eligible job first, so searching never changes a job's score.
    ranked = matching.rank(profile, jobs.index, jobs["skills"], jobs["text"])
    results = [result for result in ranked if result["name"] in shown.index]
else:
    results = [{"name": job_id, "score": None} for job_id in shown.index]

ui.results_head(len(results), source, when, scored)
if level == "Student":
    st.caption(ui.JOBS_FEW_STUDENT)
if not scored:
    st.info(ui.JOBS_NO_PROFILE)
if not results:
    st.info(ui.JOBS_EMPTY)
    st.stop()

page = ui.pager(len(results))
start = (page - 1) * ui.JOBS_PAGE_SIZE
for result in results[start:start + ui.JOBS_PAGE_SIZE]:
    ui.job_card(jobs.loc[result["name"]], result if scored else None, key=result["name"])
ui.pager(len(results), key="job_page_bottom")
