# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Skill demand across job postings."""
import streamlit as st

from src import data, ui

ui.render_shell("In-Demand Skills")
ui.page_header(ui.SKILLS_TITLE, ui.SKILLS_SUBTITLE, wave=False)
jobs, source, when = ui.get_jobs()

levels = data.available_levels(jobs, ui.CAREER_LEVELS)
level = ui.career_level_filter(levels, ui.DEFAULT_CAREER_LEVEL)
table, n_postings = data.skill_demand(jobs, level)

if table.empty:
    st.info("No skills found for this career level.")
else:
    chart_column, table_column = st.columns([1.1, 1], gap="medium")
    with chart_column.container(key="skills_chart_card"):
        ui.card_title("bar_chart", ui.SKILLS_CHART_TITLE)
        ui.show_chart(ui.skills_bar_chart(table))
    with table_column.container(key="skills_table_card"):
        ui.card_title("bar_chart", ui.SKILLS_TABLE_TITLE)
        ui.skills_table(table, level)

ui.info_banner(*ui.skills_banner_text(source, when, n_postings, level))
