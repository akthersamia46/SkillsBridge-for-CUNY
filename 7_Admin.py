# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Superadmin dashboard: job data, skills and resource status."""
import streamlit as st

from src import data, ui

ui.render_admin_shell("Dashboard")
days = ui.admin_title_row(ui.ADMIN_DASH_TITLE, ui.ADMIN_DASH_SUBTITLE)
try:
    jobs, source, when = ui.jobs_with_skills()
except Exception:  # the resource cards must still work without job data
    jobs, source, when = None, "", ""
resources = ui.admin_resources()
series = skills = None
if jobs is not None:
    series = data.postings_per_day(jobs, days)
    skills = data.skill_demand(data.in_window(jobs, days))[0].head(ui.SKILLS_TOP_N)

ui.kpi_row(data.admin_kpis(jobs, resources, days), days)
with st.container(key="adm_charts"):
    left, right = st.columns([1.45, 1], gap="medium")
    with left.container(key="adm_card_line"):
        ui.line_card(series, days)
    with right.container(key="adm_card_donut"):
        ui.donut_card(data.resources_by_type(resources))
with st.container(key="adm_bottom"):
    first, second, third = st.columns(3, gap="medium")
    with first.container(key="adm_card_skills"):
        ui.skill_bars(skills)
    with second.container(key="adm_card_health"):
        ui.health_rows(data.data_health(jobs, resources, source, when, days))
    with third.container(key="adm_card_actions"):
        ui.quick_actions(resources)
