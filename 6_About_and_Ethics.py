# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Data source, method, limitations and privacy."""
import streamlit as st

from src import ui

ui.render_shell("About & Ethics")
ui.page_header(ui.ABOUT_TITLE, ui.ABOUT_SUBTITLE, wave=False, icon=ui.ABOUT_ICON)

ui.data_source_card()
ui.steps_flow(ui.ABOUT_STEPS)
with st.container(key="about_bottom"):
    left, right = st.columns(2, gap="medium")
    with left:
        ui.icon_card("warning", ui.ABOUT_LIMITS_HEADING, ui.bullet_list(ui.ABOUT_LIMITS), "limits")
    with right:
        ui.icon_card("shield", ui.ABOUT_PRIVACY_HEADING, ui.bullet_list(ui.ABOUT_PRIVACY),
                     "privacy")
st.markdown(f'<p class="about-footer">{ui.ABOUT_FOOTER}</p>', unsafe_allow_html=True)
