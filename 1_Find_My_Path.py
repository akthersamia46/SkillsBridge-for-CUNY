# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Recommend paths from the student's profile."""
import streamlit as st

from src import ai, data, matching, model, ui

QUICK_SKILLS = ["Python", "SQL", "Excel"]

ui.render_shell("Find My Path")
ui.page_header("Find My Path",
               "Get a personalized career path based on your major, interests, and skills.")

paths = data.read_table("paths.csv")
skill_names = data.read_table("skills.csv")["skill"].tolist()
interest_options = sorted({i for value in paths["interests"] for i in value.split(";")})
saved = st.session_state.get("profile", {})
saved_skills = saved.get("skills", [])
saved_major = saved.get("major") or None
majors = ui.MAJORS if saved_major in (None, *ui.MAJORS) else [saved_major, *ui.MAJORS]


def step_heading(number, title, hint):
    st.markdown(f"<div class='sb-step'><span>{number}</span><div><b>{title}</b>"
                f"<small>{hint}</small></div></div>", unsafe_allow_html=True)


with st.container(border=True, key="profile_card"):
    with st.form("profile_form"):
        first, second, third = st.columns(3, gap="medium")
        with first:
            step_heading(1, "Education", "What you study")
            major = st.selectbox("Your major", majors,
                                 index=majors.index(saved_major) if saved_major else None,
                                 placeholder="Choose or type your major", accept_new_options=True)
            college = st.text_input("College (optional)", saved.get("college", ""),
                                    placeholder="Type your college")
        with second:
            step_heading(2, "Interests", "What you enjoy")
            interests = st.multiselect("Your interests", interest_options,
                                       saved.get("interests", []),
                                       placeholder="Choose your interests")
        with third:
            step_heading(3, "Current skills", "What you already know")
            more = st.multiselect("Skills",
                                  [s for s in skill_names if s not in QUICK_SKILLS],
                                  [s for s in saved_skills if s not in QUICK_SKILLS],
                                  placeholder="Choose your skills")
            st.caption("Common skills")
            quick = [skill for column, skill in zip(st.columns(len(QUICK_SKILLS)), QUICK_SKILLS)
                     if column.checkbox(skill, skill in saved_skills)]
        with st.container(key="profile_actions", horizontal=True, horizontal_alignment="right"):
            submitted = st.form_submit_button("Show My Paths", icon=":material/auto_awesome:",
                                              type="primary")

st.caption(f"{ai.PRIVACY_NOTE} Your profile is not saved after you close the app.")

if submitted:
    st.session_state["profile"] = {"major": (major or "").strip(), "interests": interests,
                                   "skills": quick + more, "college": college.strip()}

profile = st.session_state.get("profile")
if not profile or not matching.profile_text(profile):
    if profile:
        st.info("Add your major, interests or skills to see paths.")
    st.stop()

try:
    with st.spinner("Finding your paths..."):
        fit = model.path_probabilities(matching.profile_text(profile))
        results = [r for r in matching.recommend_paths(profile, paths, fit=fit) if r["score"]]
except Exception:
    st.error("Could not calculate paths. Please try again.")
    st.stop()

st.subheader("Recommended Paths")
if results:
    for position, (column, result) in enumerate(zip(st.columns(3), results)):
        with column:
            ui.path_card(position, result["name"], result["score"], result["missing"])
            with st.expander("Score details"):
                st.write(paths.set_index("path").loc[result["name"], "description"])
                ui.show_match(result["name"], result, result["name"])
if len(results) < 3:
    st.info("Try adding interests or skills for more paths.")

st.caption("Match % combines the path skills you have with a model trained on NYC government job "
           "postings. It is not a hiring prediction.")

ui.job_matches(profile)
st.page_link("pages/4_Job_Board.py", label="See all jobs", icon=":material/work:")
