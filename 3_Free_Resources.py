# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Search verified free resources."""
import streamlit as st

from src import data, ui

ui.render_shell("Free Resources")
ui.page_header(ui.RESOURCES_TITLE, ui.RESOURCES_SUBTITLE)
resources, is_sample = data.load_resources()
if is_sample:
    st.warning(ui.SAMPLE_WARNING)

wanted = st.session_state.pop("resource_skill_filter", None)  # from a Find My Path card
if wanted is not None:
    st.session_state["resource_skills"] = wanted
skills = st.session_state.get("resource_skills", [])

query, groups = ui.resource_filter_bar()
if skills:
    ui.skill_filter_chips(skills)

shown = data.filter_resources(resources, query, groups, skills)
if skills:  # chosen from a path's "View Free Courses" button: free ones, most relevant first
    shown = data.free_resources(shown, skills)
if shown.empty:
    st.info(ui.RESOURCES_EMPTY if len(resources) else "Resources are being verified.")
else:
    ui.resource_grid(shown, is_sample)
st.caption(ui.RESOURCES_NOTE)
