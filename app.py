# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Home page."""
from src import ui

ui.render_shell("Home")
ui.home_hero()
ui.home_cards()
ui.free_section(ui.HOME_FREE_TITLE, limit=ui.TOP_MATCHES, show_rest=False,
                hide_when_empty=True)
