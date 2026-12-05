# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Superadmin only: check, edit and verify resources. Save writes resources.csv."""
import streamlit as st

from src import data, ui

TYPES = sorted(set().union(*data.RESOURCE_GROUPS.values()))
TEXT_FIELDS = [("cost", "Cost"), ("certificate", "Certificate"), ("eligibility", "Eligibility"),
               ("college", "College"), ("official_link", "Official link")]


def edit_form(table, index):
    """Form for one resource. Save writes the file."""
    row = table.loc[index]
    current = [skill for skill in row["skills"].split(";") if skill]
    options = list(dict.fromkeys([*data.read_table("skills.csv")["skill"], *current]))
    types = TYPES if row["type"] in TYPES else [row["type"], *TYPES]
    with st.form(f"edit_{index}"):
        values = {"name": st.text_input("Name", row["name"], key=f"name_{index}"),
                  "type": st.selectbox("Type", types, index=types.index(row["type"]),
                                       key=f"type_{index}")}
        values["skills"] = ";".join(st.multiselect("Skills", options, default=current,
                                                   key=f"skills_{index}"))
        for column, label in TEXT_FIELDS:
            values[column] = st.text_input(label, row[column], key=f"{column}_{index}")
        checked = st.checkbox("I checked the official page today", key=f"checked_{index}",
                              help="Saving with this unticked removes the verified date.")
        saved = st.form_submit_button("Save", type="primary")
    if saved:
        updated, problems = data.update_resource(table, index, values, checked)
        st.session_state["admin_table"] = updated
        if checked and not problems:
            message = ("success", f"Saved and verified: {values['name']}")
        else:
            reason = "; ".join(problems) if checked else "the check box is not ticked"
            message = ("warning", f"Saved, but not verified: {reason}.")
        if not data.save_resources(updated):
            message = ("error", "Could not write data/resources.csv. Download it below instead.")
        st.session_state["admin_message"] = message
        st.rerun()


ui.render_admin_shell("Resources")
ui.page_header("Resources", "Check, edit and verify free resources.", wave=False)

if "admin_table" not in st.session_state:
    st.session_state["admin_table"] = data.read_table("resources.csv")
table = st.session_state["admin_table"]

st.write(f"**{len(data.verified_only(table))} of {len(table)}** resources verified.")
if "admin_message" in st.session_state:
    kind, text = st.session_state.pop("admin_message")
    getattr(st, kind)(text)

index = st.selectbox(
    "Resource", list(table.index), key="admin_resource",
    format_func=lambda i: f"{i + 1}. {table.at[i, 'name']}"
                          + (" (verified)" if table.at[i, "last_verified"] else ""))
if table.at[index, "official_link"].startswith("http"):
    st.link_button("Open official page", table.at[index, "official_link"],
                   icon=":material/open_in_new:")
edit_form(table, index)

st.download_button("Download resources.csv", data.resources_csv(table),
                   file_name="resources.csv", mime="text/csv", icon=":material/download:")
st.caption("Save updates data/resources.csv right away. On the online app, also download it and "
           "commit it, because Streamlit Cloud does not keep file changes.")
