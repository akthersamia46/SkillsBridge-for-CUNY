# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Superadmin sign in. Opens the Admin page when the username and password match."""
import streamlit as st

from src import ai, data, ui

ADMIN_PAGE = "pages/7_Admin.py"

ui.render_login_shell()
if st.session_state.get("is_admin"):
    st.switch_page(ADMIN_PAGE)

expected_user = str(ai.secret("ADMIN_USERNAME"))
expected_password = str(ai.secret("ADMIN_PASSWORD"))

with st.container(key="login_card"):
    ui.login_heading()
    if not expected_user or not expected_password:
        st.info("Sign in is not set up yet.")
    with st.form("admin_login"):
        username = st.text_input("Username", autocomplete="username")
        password = st.text_input("Password", type="password", autocomplete="current-password")
        submitted = st.form_submit_button("Sign in", type="primary", width="stretch")
    if submitted:
        if data.check_login(username, password, expected_user, expected_password):
            st.session_state["is_admin"] = True
            st.switch_page(ADMIN_PAGE)
        st.error("Wrong username or password.")
    st.page_link("app.py", label="Back to Home", icon=":material/arrow_back:")
