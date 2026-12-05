# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Small helpers shared by the pages."""
import base64
import html
from datetime import date
from pathlib import Path
from urllib.parse import quote

import streamlit as st
from matplotlib.figure import Figure
from matplotlib.ticker import MaxNLocator

from src import ai, data, logs, matching

SAMPLE_WARNING = ("SAMPLE DATA: these resources are placeholders, not real offers. "
                  "They disappear once real resources are verified.")


NAVY_900, NAVY_700 = "#0B2A5B", "#123E8C"
BLUE_600, BLUE_50 = "#1F6FE5", "#E6F0FD"
TEAL_600, TEAL_50 = "#14A37F", "#E3F6EF"
PURPLE_600, PURPLE_50 = "#5B4BC4", "#EEEBFA"
GREY_100, GREY_200 = "#EEF1F5", "#E3E7EE"
TEXT, TEXT_MUTED, BG = "#0F1B2D", "#4A5568", "#F6F8FC"

# (icon background, tint, badge text). Badge text is darker than the icon colour for contrast.
BLUE = (BLUE_600, BLUE_50, NAVY_900)
TEAL = (TEAL_600, TEAL_50, "#0B6B53")
PURPLE = (PURPLE_600, PURPLE_50, PURPLE_600)
PATH_STYLES = {"Data and Analytics": ("bar_chart", BLUE),
               "Software, IT and Cybersecurity": ("code", TEAL),
               "Cybersecurity": ("shield_lock", PURPLE)}

# TO CONFIRM: major list. Students can also type their own.
MAJORS = ["Accounting", "Biology", "Business", "Civil Engineering", "Computer Science",
          "Economics", "Environmental Science", "Finance", "Information Systems",
          "Mathematics", "Public Health", "Public Policy", "Statistics"]

# (page name, tab label, page file, icon)
NAV = [("Home", "Home", "app.py", "home"),
       ("Find My Path", "Find My Path", "pages/1_Find_My_Path.py", "explore"),
       ("In-Demand Skills", "Skills", "pages/2_In_Demand_Skills.py", "bar_chart"),
       ("Free Resources", "Resources", "pages/3_Free_Resources.py", "menu_book"),
       ("Job Board", "Jobs", "pages/4_Job_Board.py", "work"),
       ("About & Ethics", "About", "pages/6_About_and_Ethics.py", "info")]
# TO CONFIRM: the team's Google Form link. The button stays disabled until it is set.
FEEDBACK_URL = ""
FEEDBACK_LABEL = "Share Feedback"
LOGO_FILE = Path(__file__).resolve().parent.parent / "assets" / "logo.png"
ASSISTANT_LABEL = "AI Assistant"
FOOTER_TEXT = "Powered by The Outliers Team · CUNY"


def _svg(body, view_box):
    markup = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='{view_box}'>{body}</svg>"
    return "data:image/svg+xml," + quote(markup)


HEADER_WAVE = _svg(f"<path d='M0 0H300V120Q230 150 180 90T0 0Z' fill='{BLUE_50}'/>", "0 0 300 140")

ASSISTANT_BUBBLE = "Hi, I am here! Need help?"
ROBOT_STICKER = _svg(
    # White outline gives the sticker edge.
    f"<g stroke='#fff' stroke-width='10' stroke-linejoin='round' fill='#fff'>"
    "<circle cx='60' cy='14' r='7'/><rect x='56' y='16' width='8' height='16'/>"
    "<rect x='20' y='30' width='80' height='62' rx='24'/><rect x='8' y='48' width='14' height='28' rx='7'/>"
    "<rect x='98' y='48' width='14' height='28' rx='7'/><rect x='38' y='90' width='44' height='22' rx='10'/></g>"
    f"<rect x='57' y='16' width='6' height='16' fill='{NAVY_900}'/><circle cx='60' cy='14' r='7' fill='#FFB020'/>"
    f"<rect x='8' y='48' width='14' height='28' rx='7' fill='{NAVY_900}'/>"
    f"<rect x='98' y='48' width='14' height='28' rx='7' fill='{NAVY_900}'/>"
    f"<rect x='38' y='90' width='44' height='22' rx='10' fill='{NAVY_900}'/>"
    f"<rect x='20' y='30' width='80' height='62' rx='24' fill='{BLUE_600}'/>"
    f"<rect x='31' y='41' width='58' height='40' rx='16' fill='{NAVY_900}'/>"
    "<circle cx='47' cy='57' r='6' fill='#7DF3FF'/><circle cx='73' cy='57' r='6' fill='#7DF3FF'/>"
    "<path d='M49 69Q60 77 71 69' fill='none' stroke='#7DF3FF' stroke-width='4' stroke-linecap='round'/>"
    "<circle cx='60' cy='101' r='4' fill='#7DF3FF'/>", "0 0 120 120")

CSS = f"""
.stApp {{background:{BG};}}
h2, h3 {{font-weight:700 !important;}}
h1, h2, h3 {{color:{NAVY_900}; line-height:1.25 !important; letter-spacing:-.01em;}}
.stApp {{-webkit-font-smoothing:antialiased; text-rendering:optimizeLegibility;}}
.sb-header p, .home-sub, .about-list li {{max-width:70ch; line-height:1.55;}}
.sk-table, .job-facts, .job-count, .sb-badge {{font-variant-numeric:tabular-nums;}}
a:focus-visible, button:focus-visible {{outline:2px solid {BLUE_600} !important; outline-offset:2px;}}
.sb-header {{position:relative; padding:8px 0 4px;}}
.sb-header h1 {{font-size:36px; font-weight:800; margin:0; color:{NAVY_900} !important; position:relative;}}
.sb-header p {{color:{TEXT_MUTED}; font-size:16px; position:relative;}}
.sb-header img {{position:absolute; right:0; top:0; width:280px; pointer-events:none;}}
.st-key-profile_card, [class*="st-key-path_card"] {{background:#fff; border-radius:16px;
    border-color:{GREY_200}; box-shadow:0 4px 16px rgba(15,27,45,.06);}}
[class*="st-key-path_card"] {{height:100%;}}
.st-key-profile_card [data-testid="stForm"] {{border:0; padding:0;}}
.st-key-profile_card [data-testid="stColumn"] + [data-testid="stColumn"] {{
    border-left:1px solid {GREY_200}; padding-left:16px;}}
.st-key-profile_card [data-testid="stColumn"] [data-testid="stHorizontalBlock"] {{flex-wrap:wrap; gap:4px 16px;}}
.st-key-profile_card [data-testid="stColumn"] [data-testid="stColumn"] {{flex:0 0 auto; width:auto !important;
    min-width:0 !important; border-left:0 !important; padding-left:0 !important;}}
.sb-label {{color:{NAVY_900}; font-size:16px; font-weight:700;}}
.sb-step {{display:flex; align-items:center; gap:12px; margin-bottom:4px; color:{NAVY_900};}}
.sb-step > span {{flex:none; width:32px; height:32px; border-radius:50%; background:{BLUE_50};
    display:flex; align-items:center; justify-content:center; font-weight:700;}}
.sb-step b {{display:block; font-size:16px; line-height:1.3;}}
.sb-step small {{display:block; font-size:13px; color:{TEXT_MUTED};}}
.st-key-profile_actions {{border-top:1px solid {GREY_200}; padding-top:16px;}}
.st-key-profile_actions button {{min-height:48px; padding:0 32px; border-radius:10px;}}
[data-baseweb="tag"] {{background:{BLUE_50} !important; border-radius:10px !important;}}
[data-baseweb="tag"] span, [data-baseweb="tag"] svg {{color:{NAVY_900} !important;}}
.sb-strip {{display:flex; align-items:center; gap:12px; flex-wrap:wrap; padding:14px;
            border-radius:12px; border-bottom:1px solid {GREY_200};}}
.sb-icon {{font-family:'Material Symbols Rounded'; color:#fff; font-size:24px; width:48px;
           height:48px; border-radius:12px; display:flex; align-items:center; justify-content:center;}}
.sb-name {{flex:1; min-width:120px; color:{NAVY_900}; font-size:18px; font-weight:700;}}
.sb-badge {{background:#fff; border-radius:10px; padding:4px 10px; font-weight:700;}}
.sb-chip {{display:inline-block; background:{GREY_100}; color:{TEXT}; border-radius:10px;
           padding:6px 12px; margin:0 6px 6px 0;}}
[class*="st-key-courses"] button {{background:{NAVY_900}; color:#fff; border-radius:10px;}}
[class*="st-key-courses"] button:hover {{background:{NAVY_700}; color:#fff;}}
[class*="st-key-courses"] button span[data-has-shortcut] {{flex-direction:row-reverse;}}
@media (max-width:1199px) and (min-width:768px) {{
  .st-key-profile_card [data-testid="stHorizontalBlock"] {{flex-wrap:wrap;}}
  .st-key-profile_card [data-testid="stColumn"] {{min-width:45%;}}
}}
@media (max-width:767px) {{
  .sb-header img {{display:none;}}
  .sb-header h1 {{font-size:28px;}}
  .st-key-profile_card [data-testid="stColumn"] + [data-testid="stColumn"] {{
      border-left:0; padding-left:0;}}
  .st-key-profile_actions button {{width:100%;}}
  .st-key-profile_actions > div {{width:100% !important;}}
}}
"""


HOME_HEADLINE = ["Find your path.", "Learn free.", "Get ready for work."]
HOME_SUBTITLE = ("A simple tool to discover in-demand skills from NYC government job "
                 "postings, learn for free, and find entry-level opportunities.")
HOME_CTA = "Find My Path"
HOME_IMAGE = Path(__file__).resolve().parent.parent / "assets" / "manhantan_small.jpg"
HOME_IMAGE_ALT = "New York City skyline across the water on a sunny day"
HOME_CARDS = [
    # (icon key, title, text, target page)
    ("book", "Can I learn this free?",
     "Yes. It shows free, trusted learning resources (e.g., online courses).",
     "pages/3_Free_Resources.py"),
    ("laptop", "Is this tool free?",
     "Yes. It is completely free for all students.", "pages/3_Free_Resources.py"),
    ("signpost", "Which path suits me?",
     "Get a personalized learning and job path based on your interests and goals.",
     "pages/1_Find_My_Path.py"),
]

ICON_STROKE = (f"fill='none' stroke='{NAVY_900}' stroke-width='2.5' "
               "stroke-linecap='round' stroke-linejoin='round'")
HOME_ICONS = {
    "laptop": _svg(f"<g {ICON_STROKE}><rect x='10' y='4' width='44' height='30' rx='3'/>"
                   "<path d='M2 38H62V40A4 4 0 0 1 58 44H6A4 4 0 0 1 2 40Z'/>"
                   "<path d='M27 38V40H37V38'/></g>", "0 0 64 48"),
    "book": _svg(f"<g {ICON_STROKE}><path d='M32 10C24 4 12 4 6 6V40C12 38 24 38 32 44'/>"
                 "<path d='M32 10C40 4 52 4 58 6V40C52 38 40 38 32 44Z'/><path d='M32 10V44'/>"
                 "<path d='M2 10V44C12 42 24 42 32 46C40 42 52 42 62 44V10'/></g>", "0 0 64 48"),
    "signpost": _svg(f"<g {ICON_STROKE}><path d='M32 4V60'/><path d='M32 10H54L60 16L54 22H32Z'/>"
                     "<path d='M32 28H10L4 34L10 40H32Z'/></g>", "0 0 64 64"),
}

CSS += f"""
.home-title {{font-size:clamp(36px, 3.2vw, 52px) !important; white-space:nowrap; font-weight:800; line-height:1.08 !important;
              letter-spacing:-.5px; color:{NAVY_900} !important; margin:0; padding:0 !important;}}
.home-sub {{font-size:16px !important; line-height:1.5; color:{TEXT_MUTED}; max-width:560px; margin:20px 0 12px !important;}}
.st-key-home_cta button {{min-height:52px; padding:0 32px; border-radius:10px;
    background:{BLUE_600}; border:0;}}
.st-key-home_cta button span[data-has-shortcut] {{flex-direction:row-reverse; gap:16px;}}
.st-key-home_cta button p {{font-size:18px; font-weight:700;}}
.st-key-home_cta button:hover {{background:{NAVY_700};}}
.home-photo {{width:100%; aspect-ratio:4/3; object-fit:cover !important; border-radius:20px;
              box-shadow:0 8px 24px rgba(15,27,45,.12); display:block;}}
.home-photo-fallback {{background:linear-gradient(135deg, {NAVY_900}, {BLUE_600});}}
[class*="st-key-home_card"] {{position:relative; height:100%; margin-top:24px;}}
.home-card {{display:flex; flex-direction:column; align-items:center; text-align:center;
    min-height:272px; padding:32px 24px; background:#FAFBFD; border:1px solid {GREY_200};
    border-radius:16px; transition:box-shadow .15s, border-color .15s;}}
.home-card img {{width:96px; height:72px; margin-bottom:20px;}}
.home-card h3 {{font-size:22px; font-weight:800; color:{NAVY_900}; margin:0 0 12px; padding:0;}}
.home-card p {{font-size:16px; line-height:1.45; color:{TEXT_MUTED}; margin:0;}}
.home-title a, .home-card h3 a {{display:none;}}
[class*="st-key-home_card"]:hover .home-card {{border-color:{BLUE_600};
    box-shadow:0 4px 16px rgba(15,27,45,.08);}}
/* Invisible page link stretched over the card: keeps the session, unlike an HTML link. */
[class*="st-key-home_card"] [data-testid="stElementContainer"]:has([data-testid="stPageLink"]) {{
    position:absolute; inset:0; width:100%; height:100%;}}
[class*="st-key-home_card"] [data-testid="stPageLink"],
[class*="st-key-home_card"] [data-testid="stPageLink"] div,
[class*="st-key-home_card"] [data-testid="stPageLink"] a {{width:100%; height:100%; margin:0;}}
[class*="st-key-home_card"] [data-testid="stPageLink"] a {{background:transparent; border-radius:16px;}}
[class*="st-key-home_card"] [data-testid="stPageLink"] p {{color:transparent; font-size:1px;}}
@media (max-width:1199px) {{
    .home-card h3 {{font-size:20px;}} .home-card p {{font-size:15px;}}}}
@media (max-width:767px) {{.home-title {{font-size:30px !important;}} .home-sub {{font-size:18px !important;}}
    .st-key-home_cta button {{width:100%; min-height:60px;}}
    .home-card {{min-height:0;}} [class*="st-key-home_card"] {{margin-top:8px;}}}}
"""


@st.cache_data
def image_data_uri(path):
    """Return a local JPEG or PNG as a base64 data URI, or None if the file is missing."""
    try:
        encoded = base64.b64encode(Path(path).read_bytes()).decode()
    except OSError:
        return None
    kind = "png" if str(path).lower().endswith(".png") else "jpeg"
    return f"data:image/{kind};base64,{encoded}"


def home_hero():
    """Headline, subtitle and button on the left, skyline photo on the right."""
    left, right = st.columns([1.05, 1], gap="large", vertical_alignment="center")
    with left:
        headline = "<br>".join(f"<span>{html.escape(line)}</span>" for line in HOME_HEADLINE)
        st.markdown(f'<h1 class="home-title">{headline}</h1>'
                    f'<p class="home-sub">{html.escape(HOME_SUBTITLE)}</p>', unsafe_allow_html=True)
        with st.container(key="home_cta"):
            if st.button(HOME_CTA, type="primary", icon=":material/arrow_forward:"):
                st.switch_page("pages/1_Find_My_Path.py")
    uri = image_data_uri(str(HOME_IMAGE))
    photo = (f'<img class="home-photo" src="{uri}" alt="{HOME_IMAGE_ALT}">' if uri else
             f'<div class="home-photo home-photo-fallback" role="img" '
             f'aria-label="{HOME_IMAGE_ALT}"></div>')
    right.markdown(photo, unsafe_allow_html=True)


def home_cards():
    """Three clickable question cards."""
    for index, (column, card) in enumerate(zip(st.columns(3, gap="medium"), HOME_CARDS)):
        icon, title, text, page = card
        with column.container(key=f"home_card_{index}"):
            st.markdown(f'<div class="home-card"><img src="{HOME_ICONS[icon]}" alt="" '
                        f'aria-hidden="true"><h3>{html.escape(title)}</h3>'
                        f'<p>{html.escape(text)}</p></div>', unsafe_allow_html=True)
            st.page_link(page, label=title)


def logo_html():
    """The logo, cropped by CSS to hide the empty margins in the file."""
    uri = image_data_uri(str(LOGO_FILE))
    if not uri:
        return '<div class="sb-logo-text">Skills Bridge</div>'
    return (f'<div class="sb-logo" role="img" aria-label="Skills Bridge" '
            f'style="background-image:url({uri})"></div>')


def navbar(active):
    """Logo, page tabs and feedback button. The only public navigation."""
    with st.container(key="navbar", horizontal=True, vertical_alignment="center"):
        with st.container(key="nav_logo"):
            st.markdown(logo_html(), unsafe_allow_html=True)
            st.page_link("app.py", label="Skills Bridge home")
        with st.container(key="nav_tabs", horizontal=True, vertical_alignment="center"):
            for name, label, page, icon in NAV:
                with st.container(key="tab_active" if name == active else f"tab_{icon}"):
                    st.page_link(page, label=label, icon=f":material/{icon}:")
        with st.container(key="nav_cta"):
            st.link_button(FEEDBACK_LABEL, FEEDBACK_URL or "#", icon=":material/rate_review:",
                           disabled=not FEEDBACK_URL,
                           help=None if FEEDBACK_URL else "Feedback form coming soon")


def _log_visit(page):
    """Log a page when it is opened, not on every rerun. The superadmin is not logged."""
    changed = st.session_state.get("current_page") != page
    st.session_state["current_page"] = page
    if changed and not st.session_state.get("is_admin"):
        logs.record("visit", page)


def render_shell(active):
    """Page setup, styles, navbar and assistant. Call first on every page."""
    st.set_page_config(page_title=f"{active} | Skills Bridge for CUNY", layout="wide")
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)
    _log_visit(active)
    navbar(active)
    floating_assistant()


LOGIN_CSS = f"""
.st-key-login_card {{max-width:420px; margin:6vh auto 0; background:#fff; border:1px solid {GREY_200};
    border-radius:16px; box-shadow:0 8px 24px rgba(15,27,45,.12); padding:32px;}}
.st-key-login_card [data-testid="stForm"] {{border:0; padding:0;}}
.st-key-login_card button[kind="primaryFormSubmit"] {{min-height:48px; border-radius:10px;}}
.login-head {{text-align:center; color:{NAVY_900};}}
.login-head .sb-logo {{margin:0 auto;}}
.login-title {{font-size:24px; font-weight:800; margin-top:4px;}}
"""


def render_login_shell():
    """Page setup for the sign-in screen: app styles, no navbar or assistant."""
    st.set_page_config(page_title="Sign in | Skills Bridge for CUNY", layout="centered")
    st.markdown(f"<style>{CSS}{LOGIN_CSS}</style>", unsafe_allow_html=True)


def login_heading():
    st.markdown(f'<div class="login-head">{logo_html()}'
                '<div class="login-title" role="heading" aria-level="1">Superadmin sign in</div>'
                '</div>', unsafe_allow_html=True)


def page_header(title, subtitle, wave=True, icon=None):
    """Title and subtitle, with an optional wave on the right or icon on the left."""
    image = f'<img src="{HEADER_WAVE}" alt="" aria-hidden="true">' if wave else ""
    heading = f"<h1>{html.escape(title)}</h1>"
    if icon:
        heading = (f'<div class="sb-header-row"><img class="sb-header-icon" src="{icon}" alt="" '
                   f'aria-hidden="true">{heading}</div>')
    st.markdown(f'<div class="sb-header">{image}{heading}<p>{html.escape(subtitle)}</p></div>',
                unsafe_allow_html=True)


def path_card(position, name, score, missing):
    """One recommended path: header strip, skills to learn next and a courses button."""
    fallback = ("school", (BLUE, TEAL, PURPLE)[position % 3])
    icon, (strong, tint, badge_text) = PATH_STYLES.get(name, fallback)
    chips = "".join(f'<span class="sb-chip">{html.escape(skill)}</span>'
                    for skill in missing[:3] or ["You have the core skills"])
    with st.container(border=True, key=f"path_card_{position}"):
        st.markdown(
            f'<div class="sb-strip" style="background:{tint}">'
            f'<span class="sb-icon" style="background:{strong}" aria-hidden="true">{icon}</span>'
            f'<span class="sb-name">{html.escape(name)}</span>'
            f'<span class="sb-badge" style="color:{badge_text}">{score}% Match</span></div>'
            f'<p class="sb-label">Learn Next</p><div>{chips}</div>', unsafe_allow_html=True)
        if st.button("View Free Courses", icon=":material/arrow_forward:",
                     key=f"courses_{position}", width="stretch"):
            st.session_state["resource_skill_filter"] = missing
            st.switch_page("pages/3_Free_Resources.py")


SKILLS_TITLE = "In-Demand Skills"
SKILLS_SUBTITLE = ("See the top skills from NYC government job postings "
                   "and explore what to learn next.")
SKILLS_FILTER_LABEL = "Career Level"
SKILLS_CHART_TITLE = "Top Skills in Demand"
SKILLS_TABLE_TITLE = "Skill Breakdown"
SKILLS_TABLE_HEADERS = ["Skill", "Job Postings", "% of Postings"]
SKILLS_X_LABEL = "Number of Job Postings"
SKILLS_TOP_N = 5
CAREER_LEVELS = ["All levels", "Student", "Entry-Level", "Experienced (non-manager)",
                 "Manager", "Executive"]
DEFAULT_CAREER_LEVEL = "Entry-Level"
TINT_CARD, TINT_BORDER = "#EEF4FC", "#DCE7F7"

CARD_ICONS = {"bar_chart": _svg(
    f"<path d='M4 20V11H8V20ZM10 20V4H14V20ZM16 20V8H20V20Z' fill='{BLUE_600}'/>", "0 0 24 24")}
INFO_ICON = _svg(f"<g fill='none' stroke='{NAVY_900}' stroke-width='2.5' stroke-linecap='round'>"
                 "<circle cx='20' cy='20' r='17'/><path d='M20 18V28M20 12V12.5'/></g>", "0 0 40 40")

CSS += f"""
.st-key-level_card {{background:#fff; border:1px solid {GREY_200}; border-radius:12px;
    padding:10px 20px; box-shadow:0 2px 8px rgba(15,27,45,.05);}}
.st-key-level_card [data-testid="stIconMaterial"] {{font-size:22px; color:{BLUE_600};}}
.sb-label-lg {{font-size:16px; font-weight:700; color:{NAVY_900}; white-space:nowrap;}}
.st-key-level_card [data-baseweb="select"] > div {{min-height:42px; background:#fff;
    border:1px solid #C9D2DF; border-radius:8px; font-size:15px;}}
.st-key-skills_chart_card, .st-key-skills_table_card {{background:#fff; border:1px solid {GREY_200};
    border-radius:16px; box-shadow:0 4px 16px rgba(15,27,45,.06); height:100%; overflow:hidden;
    padding:16px 20px;}}
.stApp:has(.st-key-level_card) .sb-header {{padding:0;}}
.stApp:has(.st-key-level_card) .sb-header h1 {{font-size:28px; padding:0;}}
.stApp:has(.st-key-level_card) .sb-header p {{margin:2px 0 0; font-size:15px;}}
.sk-card-title {{display:flex; align-items:center; gap:10px; font-size:18px; font-weight:800;
    color:{NAVY_900}; margin:0 0 4px;}}
.sk-card-title img {{width:24px;}}
.sk-table {{width:100%; border-collapse:separate; border-spacing:0; font-size:15px; color:{TEXT};
    margin:0;}}
.sk-table th, .sk-table td {{border:0 !important; padding:0 16px !important; text-align:center;}}
.sk-table th {{background:{NAVY_900}; color:#fff; font-weight:700; height:44px;}}
.sk-table td {{height:44px;}}
.sk-table th + th {{border-left:1px solid #2A4A7F !important;}}
.sk-table td + td {{border-left:1px solid {GREY_200} !important;}}
.sk-table th:first-child, .sk-table td:first-child {{text-align:left;}}
.sk-table tbody tr:nth-child(odd) td {{background:{GREY_100};}}
.sr-only {{position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0);}}
.sb-banner {{display:flex; align-items:center; gap:24px; background:{TINT_CARD};
    border:1px solid {TINT_BORDER}; border-radius:16px; padding:12px 20px; margin-top:8px;}}
.sb-banner img {{width:32px; flex:none;}}
.sb-banner .divider {{width:1px; height:40px; background:#B9C6DA; flex:none;}}
.sb-banner strong {{display:block; font-size:16px; color:{NAVY_900};}}
.sb-banner small {{display:block; font-size:14px; color:{TEXT_MUTED}; margin-top:4px;}}
@media (max-width:1199px) {{.sk-table {{font-size:16px;}} .sk-card-title {{font-size:17px;}}
    .sb-label-lg {{font-size:16px;}}}}
@media (max-width:767px) {{.sk-table {{font-size:14px;}}
    .sk-table th, .sk-table td {{padding:0 8px !important;}} .sb-banner strong {{font-size:15px;}}}}
"""


def career_level_filter(levels, default):
    """Tinted card with icon, label and dropdown. Returns the chosen level."""
    with st.container(key="level_card"):
        icon, text, box, _ = st.columns([0.03, 0.12, 0.35, 0.5], vertical_alignment="center")
        icon.markdown(":material/work:")
        text.markdown(f'<span class="sb-label-lg">{SKILLS_FILTER_LABEL}</span>',
                      unsafe_allow_html=True)
        return box.selectbox(SKILLS_FILTER_LABEL, levels,
                             index=levels.index(default) if default in levels else 0,
                             label_visibility="collapsed", key="career_level")


def card_title(icon, text):
    st.markdown(f'<div class="sk-card-title" role="heading" aria-level="2">'
                f'<img src="{CARD_ICONS[icon]}" alt="" aria-hidden="true">{html.escape(text)}</div>',
                unsafe_allow_html=True)


def skills_bar_chart(table):
    """Horizontal bar chart of the top skills, largest at the top."""
    top = table.head(SKILLS_TOP_N)
    figure = Figure(figsize=(8, 3.1), dpi=150)
    figure.patch.set_alpha(0)
    axes = figure.subplots()
    axes.patch.set_alpha(0)
    axes.barh(top["Skill"], top["Postings"], height=0.6, color=BLUE_600)
    axes.invert_yaxis()
    locator = MaxNLocator(nbins=4, steps=[1, 2, 2.5, 5, 10], integer=True)
    limit = locator.tick_values(0, top["Postings"].max())[-1]
    axes.set_xlim(0, limit)
    axes.xaxis.set_major_locator(locator)
    for row, count in enumerate(top["Postings"]):
        inside = count >= 0.15 * limit
        axes.annotate(f"{count:,}", (count, row), xytext=(-8 if inside else 6, 0),
                      textcoords="offset points", va="center", ha="right" if inside else "left",
                      color="white" if inside else NAVY_900, fontsize=11, fontweight="bold")
    axes.set_xlabel(SKILLS_X_LABEL, fontsize=11, color=TEXT, labelpad=6)
    axes.tick_params(axis="y", length=0, labelsize=12, labelcolor=TEXT)
    axes.tick_params(axis="x", labelsize=10, labelcolor=TEXT)
    axes.spines[["top", "right"]].set_visible(False)
    axes.spines[["left", "bottom"]].set_color("#8A94A6")
    figure.tight_layout()
    return figure


def show_chart(figure):
    st.pyplot(figure, width="stretch")


def skills_table(table, level):
    """Navy-header striped table with the same rows as the chart."""
    head = "".join(f'<th scope="col">{name}</th>' for name in SKILLS_TABLE_HEADERS)
    body = "".join(f"<tr><td>{html.escape(row.Skill)}</td><td>{row.Postings:,}</td>"
                   f"<td>{row.Percent}%</td></tr>"
                   for row in table.head(SKILLS_TOP_N).itertuples())
    st.markdown(f'<table class="sk-table"><caption class="sr-only">Top skills in NYC government '
                f'job postings, {html.escape(level)}</caption><thead><tr>{head}</tr></thead>'
                f'<tbody>{body}</tbody></table>', unsafe_allow_html=True)


def skills_banner_text(source, when, n_postings, level):
    main = f"Based on NYC government job postings. {source}, {when}."
    details = [f"Each posting counts a skill once. Skills are found by keywords and can be missed "
               f"or over-counted. {n_postings:,} postings at this level.",
               "Includes closed and internal postings in the dataset."]
    if level == "Student":
        details.append("Few NYC government postings target students. "
                       "Try Entry-Level for more results.")
    return main, details


def info_banner(main, detail_lines):
    details = "".join(f"<small>{html.escape(line)}</small>" for line in detail_lines)
    st.markdown(f'<div class="sb-banner" role="note"><img src="{INFO_ICON}" alt="" '
                f'aria-hidden="true"><span class="divider"></span><div>'
                f'<strong>{html.escape(main)}</strong>{details}</div></div>', unsafe_allow_html=True)


RESOURCES_TITLE = "Free Resources"
RESOURCES_SUBTITLE = "Find free tools, online courses, and certificates to build in-demand skills."
RESOURCES_SEARCH_PLACEHOLDER = 'Search resources (e.g., "Python", "Data", "Excel")'
RESOURCE_TOGGLES = ["Tools", "Courses", "Certificates"]
RESOURCES_EMPTY = "No verified resources match. Try removing a filter."
RESOURCES_NOTE = "Eligibility can differ by college. Check the official page before you rely on it."
GREEN_600 = "#1E8E4E"
ICON_GRADIENT = f"linear-gradient(135deg, {BLUE_600}, {NAVY_900})"

# Skill, skills.csv category or resource type -> Material icon
RESOURCE_ICONS = {
    "Cybersecurity": "shield_lock", "Networking": "lan", "Cloud Computing": "cloud",
    "Excel": "table_chart", "Microsoft Office": "table_chart", "GIS": "map",
    "SQL": "bar_chart", "Machine Learning/AI": "bar_chart", "Software Development": "code",
    "Programming": "code", "Web": "code", "Data": "bar_chart",
    "Training": "workspace_premium", "Virtual experience": "workspace_premium",
}

SEARCH_ICON = _svg(f"<g fill='none' stroke='{NAVY_900}' stroke-width='2.5' stroke-linecap='round'>"
                   "<circle cx='11' cy='11' r='8'/><path d='M17 17L22 22'/></g>", "0 0 24 24")

CSS += f"""
.st-key-res_filter {{background:#fff; border:1px solid {GREY_200}; border-radius:16px;
    padding:8px; box-shadow:0 4px 16px rgba(15,27,45,.06); margin-top:16px;}}
.st-key-res_filter [data-testid="stTextInputRootElement"] {{height:64px; border-radius:12px;
    border:1px solid #C9D2DF; background:#fff url("{SEARCH_ICON}") no-repeat 18px center/28px;}}
.st-key-res_filter [data-testid="stTextInputRootElement"] div {{background:transparent;}}
.st-key-res_filter input {{font-size:16px; padding-left:56px !important; background:transparent;}}
[class*="st-key-res_toggle"] {{background:{BLUE_50}; border-radius:12px; min-height:56px;
    justify-content:center; padding:0 10px;}}
[class*="st-key-res_toggle"] label {{align-items:center;}}
[class*="st-key-res_toggle"] label p {{white-space:nowrap;}}
[data-testid="stLayoutWrapper"]:has(> [class*="st-key-res_card"]) {{flex:1;}}
[class*="st-key-res_toggle"] label p {{font-size:16px; font-weight:500; color:{NAVY_900};}}
[class*="st-key-res_card"] {{background:#fff; border:1px solid {GREY_200}; border-radius:16px;
    padding:20px 20px 18px; box-shadow:0 4px 16px rgba(15,27,45,.06); height:100%;
    margin-top:12px; justify-content:space-between;}}
.res-head {{display:flex; gap:12px; align-items:flex-start;}}
.res-icon, .res-info .ic {{font-family:'Material Symbols Rounded';}}
.res-icon {{font-size:26px; color:#fff; width:44px; height:44px; flex:none; border-radius:12px;
    display:flex; align-items:center; justify-content:center;}}
.res-titles {{flex:1; min-width:0;}}
.res-name {{font-size:16px; font-weight:800; line-height:1.25; color:{NAVY_900};}}
.res-sub {{font-size:14px; color:{TEXT};}}
.res-badge {{flex:none; border-radius:999px; padding:2px 8px; font-size:13px; font-weight:700;}}
.res-badge.free {{background:#DDF5EC; color:#0B6B53;}}
.res-badge.partly {{background:#FFF1D6; color:#8A5300;}}
.res-badge.unknown {{background:{GREY_100}; color:{TEXT_MUTED};}}
.res-info {{margin-top:16px; display:grid; gap:10px; font-size:15px; color:{TEXT};}}
.res-info div {{display:flex; gap:10px; align-items:flex-start;}}
.res-info .ic {{font-size:20px; color:{BLUE_600};}}
.res-info b {{color:{NAVY_900};}}
[class*="st-key-res_link"] a, [class*="st-key-res_link"] button {{height:52px; width:100%;
    background:{NAVY_900}; color:#fff !important; border:0; border-radius:10px;}}
[class*="st-key-res_link"] span[data-has-shortcut] {{flex-direction:row-reverse; gap:10px;}}
[class*="st-key-res_link"] p {{font-size:16px; font-weight:700;}}
[class*="st-key-res_link"] a:hover {{background:{NAVY_700};}}
[class*="st-key-res_link"] button:disabled {{background:{GREY_200}; color:{TEXT_MUTED} !important;}}
"""


def cost_badge(cost):
    """Return (label, CSS class, tooltip). "Free" only when the CSV says so."""
    text = cost.strip()
    if text == "Free" or text.startswith("Free ("):
        return "Free", "free", text
    if not text or "TO CONFIRM" in text or "free" not in text.lower():
        return "Cost: check link", "unknown", ""
    return "Partly free", "partly", text


def format_verified(value):
    try:
        day = date.fromisoformat(value.strip())
    except ValueError:
        return value or "Not verified (sample)"
    return f"{day:%b} {day.day}, {day.year}"


def _resource_icon(skills, kind):
    first = skills[0] if skills else ""
    categories = dict(data.read_table("skills.csv")[["skill", "category"]].values)
    return (RESOURCE_ICONS.get(first) or RESOURCE_ICONS.get(categories.get(first))
            or RESOURCE_ICONS.get(kind) or "school")


def resource_filter_bar():
    """Search box and three toggles. Returns (query, ticked groups)."""
    with st.container(key="res_filter"):
        left, right = st.columns([1.2, 1], vertical_alignment="center")
        query = left.text_input("Search resources", placeholder=RESOURCES_SEARCH_PLACEHOLDER,
                                label_visibility="collapsed", key="res_query")
        ticked = []
        for column, name in zip(right.columns([0.9, 1.05, 1.3], gap="small"), RESOURCE_TOGGLES):
            with column.container(key=f"res_toggle_{name.lower()}"):
                if st.checkbox(name, value=True, key=f"res_{name.lower()}"):
                    ticked.append(name)
    return query, ticked


def _clear_resource_skills():
    st.session_state["resource_skills"] = []


def skill_filter_chips(skills):
    chips = "".join(f'<span class="sb-chip">{html.escape(skill)}</span>' for skill in skills)
    st.markdown(f"<div>Showing resources for: {chips}</div>", unsafe_allow_html=True)
    st.button("Show all resources", on_click=_clear_resource_skills)


def resource_card(row, is_sample, key):
    skills = [s for s in row.skills.split(";") if s and s != "TO CONFIRM"]
    subtitle = " · ".join(filter(None, [row.type, ", ".join(skills[:2])]))
    label, style, tooltip = cost_badge(row.cost)
    eligibility = row.eligibility
    if not eligibility or "TO CONFIRM" in eligibility:
        eligibility = "Check the official page"
    elif row.college and "TO CONFIRM" not in row.college and not row.college.startswith("All"):
        eligibility = f"{eligibility} · {row.college}"
    icon = _resource_icon(skills, row.type)
    tile = GREEN_600 if icon == "table_chart" else ICON_GRADIENT
    esc = html.escape
    with st.container(key=f"res_card_{key}"):
        st.markdown(
            f'<div><div class="res-head">'
            f'<span class="res-icon" style="background:{tile}" aria-hidden="true">{icon}</span>'
            f'<div class="res-titles"><div class="res-name" role="heading" aria-level="3">'
            f'{esc(row.name)}</div><div class="res-sub">{esc(subtitle)}</div></div>'
            f'<span class="res-badge {style}" title="{esc(tooltip)}">{label}</span></div>'
            f'<div class="res-info"><div><span class="ic" aria-hidden="true">group</span>'
            f'<span><b>Eligibility:</b> {esc(eligibility)}</span></div>'
            f'<div><span class="ic" aria-hidden="true">calendar_month</span>'
            f'<span><b>Last verified:</b> {esc(format_verified(row.last_verified))}</span></div>'
            f'</div></div>', unsafe_allow_html=True)
        with st.container(key=f"res_link_{key}"):
            if not is_sample and row.official_link.startswith("http"):
                st.link_button("Official link", row.official_link, icon=":material/open_in_new:",
                               help=f"Official link for {row.name} (opens in new tab)",
                               width="stretch")
            else:
                st.button("Link after verification", disabled=True, key=f"res_wait_{key}",
                          width="stretch")


def resource_grid(rows, is_sample):
    """Cards, three per row."""
    cards = list(rows.itertuples())
    for start in range(0, len(cards), 3):
        for offset, (column, row) in enumerate(zip(st.columns(3, gap="medium"),
                                                   cards[start:start + 3])):
            with column:
                resource_card(row, is_sample, start + offset)


FREE_TITLE = "Free tools and courses for you"
HOME_FREE_TITLE = "Free tools and courses"
FREE_PENDING = "Free resources are being verified. Please check back soon."
FREE_SHOWN = 6
TOP_MATCHES = 3


def free_section(title, wanted_skills=(), limit=FREE_SHOWN, show_rest=True,
                 hide_when_empty=False):
    """Verified free resources only. Sample rows are never offered as real ones."""
    resources, is_sample = data.load_resources()
    free = resources.iloc[:0] if is_sample else data.free_resources(resources, wanted_skills)
    if free.empty and hide_when_empty:
        return
    st.subheader(title)
    if free.empty:
        st.info(FREE_PENDING)
    else:
        resource_grid(free.head(limit), False)
        if show_rest and len(free) > limit:
            with st.expander(f"Show {len(free) - limit} more"):
                _more_resources(free, limit)
        st.caption(RESOURCES_NOTE)
    st.page_link("pages/3_Free_Resources.py", label="See all resources", icon=":material/menu_book:")


def _more_resources(free, start):
    """The remaining cards, keyed after the first ones so widget keys stay unique."""
    for offset, row in enumerate(free.iloc[start:].itertuples()):
        resource_card(row, False, start + offset)


def match_section(title, jobs, profile, empty):
    """The best-matching open postings; postings with no match are not suggested."""
    st.subheader(title)
    ranked = matching.rank(profile, jobs.index, jobs["skills"], jobs["text"])
    best = [result for result in ranked if result["score"]][:TOP_MATCHES]
    if not best:
        st.info(empty)
    for result in best:
        job_card(jobs.loc[result["name"]], result, key=result["name"])


def job_matches(profile):
    """Internships first, then entry-level jobs. A job data failure keeps the rest of the page."""
    try:
        jobs, source, when = jobs_with_skills()
    except Exception:
        st.error("Job data is unavailable. Please try again later.")
        return
    open_jobs = data.job_board_filter(jobs).set_index("Job ID", drop=False)
    internships, others = data.split_internships(open_jobs)
    match_section("Internships that match you", internships, profile,
                  "No open NYC government internships match yet.")
    match_section("Jobs that match you", others, profile,
                  "No open NYC government entry-level jobs match yet.")
    source_line(source, when)


@st.cache_data(ttl=86400, show_spinner="Finding skills in job postings...")
def jobs_with_skills():
    jobs, source, when = data.load_jobs()
    skills = data.read_table("skills.csv")
    text = jobs[data.SKILL_TEXT_COLUMNS].replace(data.MISSING, "").agg(" ".join, axis=1)
    return jobs.assign(skills=[matching.extract_skills(t, skills) for t in text], text=text), source, when


def get_jobs():
    try:
        return jobs_with_skills()
    except Exception:
        st.error("Job data is unavailable. Please try again later.")
        st.stop()


def source_line(source, when):
    st.caption(f"{source}, {when}. NYC government jobs only, not the whole job market.")


def resources_for(skills):
    """Real (verified) resources that teach any of the skills, as text for the AI."""
    resources, is_sample = data.load_resources()
    if is_sample:
        return ""
    wanted = resources["skills"].apply(lambda v: bool(set(v.split(";")) & set(skills)))
    return resources[wanted].to_csv(index=False)


def show_match(name, result, key):
    """Matched and missing skills, plus an explanation on request."""
    st.write("**Skills you have:** " + (", ".join(result["matched"]) or "none found"))
    st.write("**Skills to build:** " + (", ".join(result["missing"]) or "none found"))
    if st.button("Explain this score", key=f"explain-{key}"):
        st.info(ai.explain(name, result, resources_for(result["missing"])))
        st.caption(ai.PRIVACY_NOTE)


CHAT_GREETING = "Hello! I'm your Skills Bridge Assistant."
CHAT_HELP = "Ask me anything about skills, learning resources, career paths, or jobs."
CHAT_SUGGEST_HEADING = "Try asking me:"
CHAT_PLACEHOLDER = "Ask about paths, skills, resources, or jobs..."
CHAT_NOTICE = f"{ai.PRIVACY_NOTE} Messages are sent to OpenAI to get an answer, and your questions are saved."
CHAT_NO_KEY = "The assistant is not set up yet. Use Find My Path and Free Resources meanwhile."
CHAT_SUGGESTIONS = [
    # (key, icon, label, action, value)
    ("skills", "school", "Which skills are in demand?", "ask", "Which skills are in demand?"),
    ("courses", "menu_book", "Suggest free courses.", "ask", "Suggest free courses."),
    ("jobs", "work", "Find entry-level jobs.", "page", "pages/4_Job_Board.py"),
    ("path", "signpost", "What career path suits me?", "ask", "What career path suits me?"),
]
PILL_BG, PILL_BORDER = "#EAF2FD", "#D6E4F7"

CHAT_ICON = _svg(
    f"<g fill='none' stroke='{NAVY_900}' stroke-width='3' stroke-linejoin='round'>"
    "<path d='M8 4H64A6 6 0 0 1 70 10V38A6 6 0 0 1 64 44H24L10 54V44H8A6 6 0 0 1 2 38V10"
    "A6 6 0 0 1 8 4Z'/></g>"
    f"<g fill='{NAVY_900}'><circle cx='22' cy='24' r='3.5'/><circle cx='36' cy='24' r='3.5'/>"
    "<circle cx='50' cy='24' r='3.5'/></g>", "0 0 72 56")

ROBOT = _svg(
    "<defs><linearGradient id='bg' x1='0' y1='0' x2='1' y2='1'>"
    "<stop offset='0' stop-color='#DCEBFD'/><stop offset='1' stop-color='#B9D6FB'/>"
    "</linearGradient></defs>"
    "<rect x='4' y='4' width='120' height='104' rx='18' fill='url(#bg)'/>"
    f"<line x1='64' y1='14' x2='64' y2='28' stroke='{NAVY_900}' stroke-width='4'/>"
    f"<circle cx='64' cy='12' r='6' fill='{NAVY_900}'/>"
    f"<circle cx='26' cy='62' r='9' fill='{BLUE_600}'/>"
    f"<circle cx='102' cy='62' r='9' fill='{BLUE_600}'/>"
    f"<rect x='28' y='28' width='72' height='62' rx='26' fill='#fff' stroke='{BLUE_600}' "
    "stroke-width='3'/>"
    f"<rect x='38' y='42' width='52' height='34' rx='16' fill='{NAVY_900}'/>"
    "<ellipse cx='54' cy='56' rx='5' ry='6' fill='#5EC8F5'/>"
    "<ellipse cx='74' cy='56' rx='5' ry='6' fill='#5EC8F5'/>"
    "<path d='M56 66Q64 72 72 66' fill='none' stroke='#5EC8F5' stroke-width='3' "
    "stroke-linecap='round'/>"
    f"<rect x='50' y='90' width='28' height='10' rx='5' fill='{BLUE_600}'/>", "0 0 128 112")

SEND_ICON = _svg("<path d='M3 11L21 3L14 21L11 13Z' fill='none' stroke='#fff' stroke-width='2' "
                 "stroke-linejoin='round'/><path d='M11 13L21 3' stroke='#fff' stroke-width='2'/>",
                 "0 0 24 24")

CSS += f"""
.sb-header-row {{display:flex; align-items:center; gap:20px; position:relative;}}
.sb-header img.sb-header-icon {{position:static; width:72px; height:56px; display:block;}}
.chat-hello {{display:flex; align-items:center; gap:12px; background:{TINT_CARD};
    border-radius:16px; padding:12px;}}
.chat-hello img {{width:64px; height:56px; flex:none;}}
.chat-hello h2 {{font-size:16px !important; font-weight:800; color:{NAVY_900}; margin:0; padding:0;
    line-height:1.3 !important;}}
.chat-hello p {{font-size:14px; color:{TEXT_MUTED}; margin:4px 0 0;}}
.chat-try {{font-size:15px !important; font-weight:800; color:{NAVY_900}; margin:0;
    padding:8px 0 0 !important;}}
.chat-hello h2 a, .chat-try a, .chat-hello h2 span a, .chat-try span a {{display:none;}}
[class*="st-key-chat_pill"] button {{min-height:44px; background:{PILL_BG};
    border:1px solid {PILL_BORDER}; border-radius:999px; padding:4px 16px; color:{NAVY_900};}}
[class*="st-key-chat_pill"] button p {{font-size:14px; font-weight:500; line-height:1.3;}}
[class*="st-key-chat_pill"] button:hover {{border-color:{BLUE_600}; background:{PILL_BG};
    color:{NAVY_900}; box-shadow:0 2px 10px rgba(31,111,229,.15);}}
.chat-notice {{font-size:12px !important; line-height:1.4; color:{TEXT_MUTED}; margin:0;}}
[data-testid="stChatInput"] > div {{border:1px solid {PILL_BORDER}; border-radius:12px;
    background:#fff; align-items:center;}}
[data-testid="stChatInput"] > div:focus-within {{border-color:{BLUE_600};}}
[data-testid="stChatInput"] div[data-baseweb] {{background:transparent; border:0;}}
[data-testid="stChatInput"] textarea {{font-size:16px; background:transparent;}}
[data-testid="stChatInputSubmitButton"] {{width:44px; height:40px; border-radius:8px;
    background:{BLUE_600} url("{SEND_ICON}") no-repeat center/22px !important;}}
[data-testid="stChatInputSubmitButton"] svg, [data-testid="stChatInputSubmitButton"] span {{
    visibility:hidden;}}
[data-testid="stChatInputSubmitButton"]:hover {{background-color:{NAVY_700} !important;}}
[data-testid="stChatInputSubmitButton"]:disabled {{background-color:#9DB9E8 !important;}}
[data-testid="stChatMessage"] {{background:#fff; border:1px solid {GREY_200};
    border-radius:14px 14px 14px 4px; padding:10px 12px; gap:8px;}}
[class*="st-key-chat_user"] [data-testid="stChatMessage"] {{background:{BLUE_50};
    border-color:{PILL_BORDER}; border-radius:14px 14px 4px 14px; text-align:right;}}
[class*="st-key-chat_user"] [data-testid^="stChatMessageAvatar"] {{display:none;}}
[data-testid="stChatMessage"] p, [data-testid="stChatMessage"] li {{font-size:15px;
    line-height:1.5; color:{TEXT};}}
.st-key-assistant {{position:fixed; right:24px; bottom:52px; z-index:999; width:auto !important;
    animation:sb-float 3s ease-in-out infinite;}}
.st-key-assistant:hover, .st-key-assistant:focus-within {{animation-play-state:paused;}}
@keyframes sb-float {{0%, 100% {{transform:translateY(0);}} 50% {{transform:translateY(-12px);}}}}
@media (prefers-reduced-motion:reduce) {{.st-key-assistant {{animation:none;}}}}
.st-key-assistant button {{width:96px; height:96px; min-height:96px; padding:0; border:0;
    border-radius:50%; background:transparent url("{ROBOT_STICKER}") center/contain no-repeat;
    filter:drop-shadow(0 8px 10px rgba(15,27,45,.3)); transition:scale .15s;}}
.st-key-assistant button:hover, .st-key-assistant button:focus,
.st-key-assistant button:active, .st-key-assistant button[aria-expanded="true"] {{
    background:transparent url("{ROBOT_STICKER}") center/contain no-repeat; scale:1.08;}}
.st-key-assistant::before {{content:"{ASSISTANT_BUBBLE}"; position:absolute; right:8px;
    bottom:calc(100% + 10px); white-space:nowrap; pointer-events:none; background:#fff; color:{NAVY_900};
    font-size:14px; font-weight:700; padding:8px 14px; border:2px solid {BLUE_600};
    border-radius:16px 16px 4px 16px; box-shadow:0 6px 16px rgba(15,27,45,.18);}}
.st-key-assistant:has(button[aria-expanded="true"])::before {{display:none;}}
/* The label stays for screen readers; only the sticker shows. */
.st-key-assistant button * {{opacity:0; font-size:1px;}}
[data-testid="stPopoverBody"]:has(.st-key-assistant_panel) {{width:400px;
    max-width:calc(100vw - 24px); max-height:calc(100vh - 150px); overflow-y:auto; padding:14px;}}
@media (max-width:767px) {{
    .st-key-assistant {{right:12px; bottom:46px;}}
    .st-key-assistant button {{width:72px; height:72px; min-height:72px;}}}}

/* Page spacing: room for the navbar above and the floating button below. */
[data-testid="stMainBlockContainer"] {{padding-top:.5rem; padding-bottom:5.5rem;}}
/* Sticky navbar. Streamlit's own header would cover it, so it is hidden on these pages. */
.stApp:has(.st-key-navbar) [data-testid="stHeader"] {{display:none;}}
[data-testid="stLayoutWrapper"]:has(> .st-key-navbar) {{position:sticky; top:0; z-index:998;
    background:{BG}; padding:8px 0;}}
[data-testid="stMainBlockContainer"]::after {{content:"{FOOTER_TEXT}"; position:fixed;
    left:0; right:0; bottom:0; z-index:998; height:36px; line-height:36px; text-align:center;
    font-size:13px; font-weight:600; letter-spacing:.02em; color:#fff; background:{NAVY_900};
    border-top:3px solid {BLUE_600};}}
.st-key-navbar {{background:#fff; border:1px solid {GREY_200}; border-radius:16px; padding:10px 20px;
    box-shadow:0 4px 16px rgba(15,27,45,.08); flex-wrap:nowrap; gap:16px;}}
.st-key-navbar > [data-testid="stLayoutWrapper"]:has(> .st-key-nav_logo), .st-key-navbar > [data-testid="stLayoutWrapper"]:has(> .st-key-nav_cta) {{flex:0 0 auto !important; width:auto !important;}}
.st-key-navbar > [data-testid="stLayoutWrapper"]:has(> .st-key-nav_tabs) {{flex:1 1 0 !important; min-width:0; width:auto !important;}}
.sb-logo {{width:150px; aspect-ratio:1441/457; background-repeat:no-repeat;
    background-size:150.73% auto; background-position:39.4% 58.8%;}}
.st-key-nav_logo [data-testid="stMarkdownContainer"] {{margin:0;}}
.st-key-nav_logo {{gap:0;}}
.st-key-navbar {{min-height:76px;}}
.sb-logo-text {{font-size:20px; font-weight:800; color:{NAVY_900}; white-space:nowrap;}}
.st-key-nav_logo {{position:relative; flex:0 0 auto; width:auto !important; min-width:150px;}}
/* Invisible page link over the logo: goes Home and keeps the session. */
.st-key-nav_logo [data-testid="stElementContainer"]:has([data-testid="stPageLink"]) {{
    position:absolute; inset:0; width:100%; height:100%;}}
.st-key-nav_logo [data-testid="stPageLink"], .st-key-nav_logo [data-testid="stPageLink"] div,
.st-key-nav_logo [data-testid="stPageLink"] a {{width:100%; height:100%; margin:0;
    background:transparent;}}
.st-key-nav_logo [data-testid="stPageLink"] p {{color:transparent; font-size:1px;}}
.st-key-nav_tabs {{justify-content:center; gap:4px;
    border-left:1px solid {GREY_200}; border-right:1px solid {GREY_200}; padding:0 12px;}}
.st-key-nav_tabs > div {{flex:0 0 auto; width:auto !important; min-width:0 !important;}}
.st-key-nav_tabs a, .st-key-nav_cta a, .st-key-nav_cta button {{justify-content:center; min-height:48px; padding:0 14px;
    border-radius:10px; margin:0;}}
.st-key-nav_tabs a p {{font-size:15px; font-weight:600; color:{NAVY_900}; white-space:nowrap;}}
.st-key-nav_tabs a span {{color:{NAVY_900};}}
.st-key-nav_tabs a:hover {{background:{BLUE_50};}}
.st-key-tab_active a, .st-key-tab_active a:hover {{background:{NAVY_900} !important;}}
.st-key-tab_active a p, .st-key-tab_active a span {{color:#fff !important;}}
.st-key-nav_cta {{flex:0 0 auto; width:auto !important;}}
.st-key-nav_cta a, .st-key-nav_cta button {{background:{BLUE_600}; border:0; padding:0 20px;}}
.st-key-nav_cta a:hover {{background:{NAVY_700};}}
.st-key-nav_cta a p, .st-key-nav_cta a span, .st-key-nav_cta button p,
.st-key-nav_cta button span {{color:#fff !important; font-weight:700; white-space:nowrap;}}
.st-key-nav_cta a[disabled] {{background:{BLUE_600} !important; opacity:.65; cursor:default;}}
@media (max-width:1199px) {{
    .st-key-navbar {{flex-wrap:wrap; justify-content:space-between; padding:10px 12px;}}
    .st-key-navbar > [data-testid="stLayoutWrapper"]:has(> .st-key-nav_tabs) {{order:3; flex:1 1 100% !important;}}
    .st-key-nav_tabs {{border:0; border-top:1px solid {GREY_200};
        padding:8px 0 0;}}
    .st-key-nav_tabs > div {{flex:1 1 0;}}
    .st-key-nav_tabs [class*="st-key-tab_"], .st-key-nav_tabs [data-testid="stElementContainer"],
    .st-key-nav_tabs [data-testid="stPageLink"], .st-key-nav_tabs [data-testid="stPageLink"] div {{
        width:100% !important;}}
    .st-key-nav_tabs a {{flex-direction:column; gap:2px; padding:4px 2px; width:100%;}}
    .st-key-nav_tabs a span {{margin:0;}}
    .st-key-nav_tabs a p {{font-size:13px; white-space:normal; text-align:center; line-height:1.2;}}}}
@media (max-width:767px) {{
    .st-key-nav_tabs > div {{flex:1 1 30%;}}
    .sb-logo {{width:130px;}} .st-key-nav_logo {{min-width:130px;}}
    .st-key-nav_cta a, .st-key-nav_cta button {{min-height:44px; padding:0 12px;}}}}
"""


def chat_greeting():
    """Light-blue card: robot, divider, greeting and help line."""
    st.markdown(f'<div class="chat-hello" role="note"><img src="{ROBOT}" alt="" aria-hidden="true">'
                f'<span class="divider"></span><div><h2>{html.escape(CHAT_GREETING)}</h2>'
                f'<p>{html.escape(CHAT_HELP)}</p></div></div>', unsafe_allow_html=True)


def chat_suggestions():
    """Heading and 4 pill buttons. Returns the question to ask, or None."""
    st.markdown(f'<h3 class="chat-try">{CHAT_SUGGEST_HEADING}</h3>', unsafe_allow_html=True)
    picked = None
    for key, icon, label, action, value in CHAT_SUGGESTIONS:
        with st.container(key=f"chat_pill_{key}"):
            if st.button(label, icon=f":material/{icon}:", width="stretch"):
                if action == "page":
                    st.switch_page(value)
                picked = value
    return picked


def chat_messages(history, start=0):
    """Show messages from position start. Text is Markdown only, never HTML."""
    for index, message in enumerate(history[start:], start):
        role = message["role"]
        with st.container(key=f"chat_{role}_{index}"):
            avatar = ":material/smart_toy:" if role == "assistant" else None
            st.chat_message(role, avatar=avatar).markdown(message["content"])


def answer_question(history):
    """Ask the assistant. It gets public app content only, never the student's profile."""
    resources, is_sample = data.load_resources()
    return ai.chat(history,
                   data.read_table("paths.csv").to_csv(index=False),
                   ", ".join(data.read_table("skills.csv")["skill"]),
                   "" if is_sample else resources.to_csv(index=False),
                   chat_context())


@st.fragment
def assistant_panel():
    """Chat inside the pop-up. A fragment, so a message does not redraw the page."""
    with st.container(key="assistant_panel"):
        st.markdown(f'<p class="chat-notice">{html.escape(CHAT_NOTICE)}</p>',
                    unsafe_allow_html=True)
        if not ai.secret("OPENAI_API_KEY"):
            st.warning(CHAT_NO_KEY)
        body = st.container(height=380, border=False)
        typed = st.chat_input(CHAT_PLACEHOLDER, max_chars=1000, key="chat_input")
        history = st.session_state.setdefault("chat", [])
        with body:
            first = st.empty()
            picked = None
            if not history and not typed:
                with first.container():
                    chat_greeting()
                    picked = chat_suggestions()
            question = typed or picked
            if question:
                first.empty()  # the greeting hides once a question is asked
                history.append({"role": "user", "content": question})
                if not st.session_state.get("is_admin"):
                    logs.record("chat", st.session_state.get("current_page", ""), question)
            chat_messages(history)
            if question:
                with st.spinner("Thinking…"):
                    history.append({"role": "assistant", "content": answer_question(history)})
                chat_messages(history, len(history) - 1)


def floating_assistant():
    """Button fixed at the bottom right that opens the chat on any page."""
    with st.container(key="assistant"):
        with st.popover(ASSISTANT_LABEL, icon=":material/smart_toy:", key="assistant_open",
                        on_change="rerun"):
            assistant_panel()


JOBS_TITLE = "Job Board"
JOBS_SUBTITLE = "Explore entry-level and early-career jobs from NYC government agencies."
JOBS_SEARCH_PLACEHOLDER = 'Search jobs (e.g., "analyst", "IT", "data")'
JOBS_LEVEL_OPTIONS = ["Student & Entry-Level", *data.EARLY_LEVELS]
JOBS_DEFAULT_LEVEL = "Entry-Level"
JOBS_ALL_CATEGORIES = "All Categories"
JOBS_RESULTS = "Job Results"
JOBS_APPLY = "How to apply"
JOBS_SKILLS_LABEL = "Required Skills:"
JOBS_EMPTY = "No open student or entry-level jobs match."
JOBS_NO_PROFILE = "Complete Find My Path to see match scores."
JOBS_FEW_STUDENT = ("Few NYC government postings target students. "
                    "Try Entry-Level for more results.")
JOBS_PAGE_SIZE = 10
NYC_JOBS_URL = "https://cityjobs.nyc.gov/"

# (icon, words looked for in the category, words looked for in the title). First match wins.
JOB_ICON_RULES = [
    ("shield_lock", (), ("cyber", "security")),
    ("code", ("Technology",), ()),
    ("bar_chart", ("Policy, Research",), ("analyst", "data")),
    ("engineering", ("Engineering",), ()),
    ("health_and_safety", ("Health",), ()),
    ("gavel", ("Legal",), ()),
    ("payments", ("Finance",), ()),
]

CSS += f"""
.st-key-job_filter {{background:#fff; border:1px solid {GREY_200}; border-radius:16px;
    padding:16px 20px; box-shadow:0 4px 16px rgba(15,27,45,.06); margin-top:16px;}}
.st-key-job_filter [data-testid="stColumn"] + [data-testid="stColumn"] {{
    border-left:1px solid {GREY_200}; padding-left:20px;}}
.st-key-job_filter [data-testid="stWidgetLabel"] p {{font-size:15px; font-weight:700;
    color:{NAVY_900};}}
.st-key-job_filter [data-testid="stTextInputRootElement"] {{height:52px; border-radius:10px;
    border:1px solid #C9D2DF; background:#fff url("{SEARCH_ICON}") no-repeat 16px center/24px;}}
.st-key-job_filter [data-testid="stTextInputRootElement"] div {{background:transparent;}}
.st-key-job_filter input {{font-size:16px; padding-left:50px !important; background:transparent;}}
.st-key-job_filter [data-baseweb="select"] > div {{min-height:52px; border-radius:10px;
    border:1px solid #C9D2DF; font-size:16px; background:#fff;}}
.job-results {{display:inline; font-size:24px !important; font-weight:800; color:{NAVY_900};
    margin:0 16px 0 0; padding:0 !important;}}
.job-results a, .job-results span a, .job-title a, .job-title span a {{display:none;}}
.job-source {{display:inline-block; background:{TEAL_50}; color:#0B6B53; border-radius:999px;
    padding:4px 16px; font-size:14px; font-weight:500; vertical-align:6px;}}
.job-count {{text-align:right; font-size:16px; color:{TEXT_MUTED}; margin:0;}}
[class*="st-key-job_card"] {{background:#fff; border:1px solid {GREY_200}; border-radius:16px;
    padding:20px 24px 18px; box-shadow:0 4px 16px rgba(15,27,45,.06); margin-top:6px;}}
.job-head {{display:flex; gap:18px; align-items:center;}}
.job-icon {{font-family:'Material Symbols Rounded'; font-size:28px; color:#fff; width:64px;
    height:64px; flex:none; border-radius:14px; display:flex; align-items:center;
    justify-content:center; background:{ICON_GRADIENT};}}
.job-text {{min-width:0; flex:1;}}
.job-title {{font-size:18px !important; line-height:1.25 !important; font-weight:800;
    color:{NAVY_900}; margin:0; padding:0 !important; font-weight:800 !important; display:-webkit-box; -webkit-line-clamp:2;
    -webkit-box-orient:vertical; overflow:hidden;}}
.job-agency {{font-size:15px; color:{TEXT_MUTED}; margin:2px 0 0;}}
.job-match {{display:inline-block; background:{TEAL_50}; color:#0B6B53; border-radius:999px;
    padding:2px 12px; font-size:14px; font-weight:700; margin-top:4px;}}
[class*="st-key-job_row"] [data-testid="stColumn"]:nth-child(2) {{
    border-left:1px solid {GREY_200}; padding-left:24px;}}
.job-facts {{display:grid; gap:8px; font-size:15px; color:{TEXT};}}
.job-facts div {{display:flex; gap:10px; align-items:center;}}
.job-facts .ic, .job-skills .ic {{font-family:'Material Symbols Rounded'; font-size:20px;
    color:{TEAL_600};}}
.job-facts b, .job-skills b {{color:{NAVY_900};}}
.job-skills {{display:flex; flex-wrap:wrap; gap:10px; align-items:center; font-size:15px; padding-bottom:8px;}}
.job-chip {{background:{TEAL_50}; color:{NAVY_900}; border:1px solid transparent;
    border-radius:999px; padding:3px 14px; font-size:14px;}}
.job-chip.missing {{background:#fff; border:1px dashed {TEAL_600};}}
.job-chip.none {{background:{GREY_100}; color:{TEXT_MUTED};}}
[class*="st-key-job_apply"] button {{min-height:52px; background:{NAVY_900}; color:#fff;
    border:0; border-radius:10px;}}
[class*="st-key-job_apply"] button p {{font-size:16px; font-weight:700; color:#fff;}}
[class*="st-key-job_apply"] button span {{color:#fff;}}
[class*="st-key-job_apply"] button:hover, [class*="st-key-job_apply"] button:focus,
[class*="st-key-job_apply"] button[aria-expanded="true"],
[class*="st-key-job_apply"] button:active {{background:{NAVY_700}; color:#fff;}}
[class*="st-key-job_pager"] button {{width:100%; background:{NAVY_900}; color:#fff; border:0;
    border-radius:10px;}}
[class*="st-key-job_pager"] button:hover {{background:{NAVY_700}; color:#fff;}}
[class*="st-key-job_pager"] button:disabled {{background:{GREY_200}; color:{TEXT_MUTED};}}
.job-page {{text-align:center; margin:0; color:{TEXT};}}
@media (max-width:1199px) and (min-width:768px) {{
    .st-key-job_filter [data-testid="stHorizontalBlock"],
    [class*="st-key-job_row"] [data-testid="stHorizontalBlock"] {{flex-wrap:wrap;}}
    .st-key-job_filter [data-testid="stColumn"],
    [class*="st-key-job_row"] [data-testid="stColumn"] {{min-width:100%;}}
    .st-key-job_filter [data-testid="stColumn"] + [data-testid="stColumn"],
    [class*="st-key-job_row"] [data-testid="stColumn"]:nth-child(2) {{border-left:0;
        padding-left:0;}}}}
@media (max-width:767px) {{
    .st-key-job_filter [data-testid="stColumn"] + [data-testid="stColumn"],
    [class*="st-key-job_row"] [data-testid="stColumn"]:nth-child(2) {{border-left:0;
        padding-left:0;}}
    .job-title {{-webkit-line-clamp:4;}} .job-count {{text-align:left;}}
    [class*="st-key-job_card"] {{padding:16px;}}}}
"""


def _safe(value):
    """Escape CSV text for HTML. "$" is encoded so Markdown does not read it as maths."""
    return html.escape(" ".join(str(value).split())).replace("$", "&#36;")


def _first_page():
    st.session_state["job_page"] = 1


def _go_to_page(number):
    st.session_state["job_page"] = number


def job_filter_bar(categories):
    """Search, career level and category in one card. Returns (query, level, category)."""
    with st.container(key="job_filter"):
        search, level_box, category_box = st.columns([1.4, 0.9, 1], vertical_alignment="bottom")
        query = search.text_input("Search jobs", placeholder=JOBS_SEARCH_PLACEHOLDER,
                                  label_visibility="collapsed", key="job_query",
                                  on_change=_first_page)
        level = level_box.selectbox("Career Level", JOBS_LEVEL_OPTIONS,
                                    index=JOBS_LEVEL_OPTIONS.index(JOBS_DEFAULT_LEVEL),
                                    key="job_level", on_change=_first_page)
        category = category_box.selectbox("Category", [JOBS_ALL_CATEGORIES, *categories],
                                          key="job_category", on_change=_first_page)
    return query, level, category


def results_head(count, source, when, scored):
    left, right = st.columns([3, 1], vertical_alignment="center")
    left.markdown(f'<div><h2 class="job-results">{JOBS_RESULTS}</h2>'
                  f'<span class="job-source">{_safe(source)} · {_safe(when)}</span></div>',
                  unsafe_allow_html=True)
    right.markdown(f'<p class="job-count">{count:,} {"job" if count == 1 else "jobs"} found</p>',
                   unsafe_allow_html=True)
    note = "NYC government jobs only, not the whole job market."
    st.caption(f"{note} {matching.SCORE_NOTE}" if scored else note)


def job_icon(title, category):
    name = title.lower().replace("social security", "")
    for icon, in_category, in_title in JOB_ICON_RULES:
        if any(w in category for w in in_category) or any(w in name for w in in_title):
            return icon
    return "work"


def _skill_chips(skills, result):
    if not skills:
        return f'<span class="job-chip none">{matching.NO_SCORE}</span>'
    if result is None:
        chips = [("", skill) for skill in skills]
    else:
        chips = ([("", f"✓ {skill}") for skill in result["matched"]]
                 + [(" missing", skill) for skill in result["missing"]])
    shown = "".join(f'<span class="job-chip{style}">{_safe(text)}</span>'
                    for style, text in chips[:4])
    if len(chips) > 4:
        shown += f'<span class="job-chip none">+{len(chips) - 4} more</span>'
    return shown


def apply_popover(job, key):
    """Official instructions from the posting. Nothing is submitted from the app."""
    with st.container(key=f"job_apply_{key}"):
        with st.popover(JOBS_APPLY, icon=":material/open_in_new:", width="stretch",
                        help=f"How to apply for {job['Business Title']}"):
            st.markdown(f"**Job ID:** {key} (search NYC Jobs with this number)")
            st.text(job["To Apply"])
            st.text(f"Posting type: {job['Posting Type']}\nCareer level: {job['Career Level']}\n"
                    f"Location: {job['Work Location']}")
            st.link_button("Open NYC Jobs", NYC_JOBS_URL, icon=":material/open_in_new:")
            st.caption("Apply only on the official NYC Jobs site.")


def job_card(job, result, key):
    """One horizontal card. result is None when there is no profile."""
    title = job["Business Title"]
    salary = data.format_salary(job["Salary Range From"], job["Salary Range To"],
                                job["Salary Frequency"])
    badge = ""
    if result and result["score"] is not None:
        badge = f'<span class="job-match">{result["score"]}% match</span>'
    with st.container(key=f"job_card_{key}"):
        with st.container(key=f"job_row_{key}"):
            left, middle, right = st.columns([1.5, 1.15, 0.7], vertical_alignment="center")
            left.markdown(
                f'<div class="job-head"><span class="job-icon" aria-hidden="true">'
                f'{job_icon(title, job.get("Job Category", ""))}</span><div class="job-text">'
                f'<h3 class="job-title" title="{_safe(title)}">{_safe(title)}</h3>'
                f'<p class="job-agency">{_safe(job["Agency"])}</p>{badge}</div></div>',
                unsafe_allow_html=True)
            middle.markdown(
                f'<div class="job-facts"><div><span class="ic" aria-hidden="true">paid</span>'
                f'<span><b>Salary:</b> {_safe(salary)}</span></div>'
                f'<div><span class="ic" aria-hidden="true">calendar_month</span><span>'
                f'<b>Closing:</b> {data.format_closing(job["Post Until"])}</span></div></div>',
                unsafe_allow_html=True)
            with right:
                apply_popover(job, key)
        st.markdown(f'<div class="job-skills"><span class="ic" aria-hidden="true">layers</span>'
                    f'<b>{JOBS_SKILLS_LABEL}</b>{_skill_chips(job["skills"], result)}</div>',
                    unsafe_allow_html=True)
        if result and result["missing"]:
            why, courses, _ = st.columns([1, 1.6, 1], vertical_alignment="center")
            with why.popover("Why this score?", type="tertiary"):
                show_match(title, result, key)
            if courses.button("Free courses for missing skills →", type="tertiary",
                              key=f"job_courses_{key}"):
                st.session_state["resource_skill_filter"] = result["missing"]
                st.switch_page("pages/3_Free_Resources.py")


def pager(total, key="job_page"):
    """Previous / page x of y / Next. Both pagers share one page number."""
    pages = max((total - 1) // JOBS_PAGE_SIZE + 1, 1)
    page = min(st.session_state.get("job_page", 1), pages)
    if pages > 1:
        with st.container(key=f"job_pager_{key}"):
            back, label, forward = st.columns(3, vertical_alignment="center")
            back.button("Previous", disabled=page == 1, key=f"{key}_back", width="stretch",
                        on_click=_go_to_page, args=(page - 1,))
            label.markdown(f'<p class="job-page">Page {page} of {pages}</p>',
                           unsafe_allow_html=True)
            forward.button("Next", disabled=page == pages, key=f"{key}_next", width="stretch",
                           on_click=_go_to_page, args=(page + 1,))
    return page


ABOUT_TITLE = "About & Ethics"
ABOUT_SUBTITLE = "What this tool does, how it works, and how we use data responsibly."
ABOUT_SOURCE_HEADING = "Data Source"
ABOUT_SOURCE_TEXT = "NYC Open Data — public job postings from NYC government agencies."
ABOUT_SOURCE_LINK = ("Jobs NYC Postings", "https://data.cityofnewyork.us/City-Government/"
                     "Jobs-NYC-Postings/kpav-sd4t/about_data")
ABOUT_STEPS_HEADING = "How It Works"
ABOUT_STEPS = [  # (number, icon key, label, explanation for the tooltip and screen readers)
    (1, "collect", "Collect", "Load NYC government job postings from NYC Open Data."),
    (2, "clean", "Clean", "Remove duplicates, keep one row per Job ID, fix dates and salaries."),
    (3, "extract", "Extract Skills", "Find skills with keyword patterns in each posting."),
    (4, "recommend", "Recommend", "Compare your skills and interests with paths and jobs."),
]
ABOUT_METHOD_TITLE = "How the score is calculated"
ABOUT_METHOD = [
    "One row is kept per Job ID, preferring the external posting.",
    "Skills are found by keyword patterns in the description, minimum requirements and "
    "preferred skills.",
    f"Score = {matching.OVERLAP_WEIGHT:.0%} skill overlap + {matching.SIMILARITY_WEIGHT:.0%} "
    "text similarity (TF-IDF and cosine similarity).",
    "For career paths on Find My Path, the text part comes instead from a model (Logistic "
    "Regression) trained on NYC government job postings. If it recognizes no word in your "
    "profile, text similarity is used.",
    f'A job with no skills found shows "{matching.NO_SCORE}".',
    "Path skills are those that appear more often in related job titles than in all postings.",
    f"**{matching.SCORE_NOTE}**",
]
ABOUT_LIMITS_HEADING = "Limitations"
ABOUT_LIMITS = [
    "Based on available job postings only.",
    "NYC government jobs only — not the whole NYC job market.",
    "Skill extraction is automated and not perfect; synonyms can be missed.",
    "Few postings target students. Paths use all career levels.",
    "Resource eligibility differs by college. Check the official page.",
]
ABOUT_PRIVACY_HEADING = "Privacy"
ABOUT_PRIVACY = [
    "No login and no database. We do not ask for personal information.",
    "Your selections stay only in your current app session and are not saved.",
    "We keep a log of pages opened and questions typed in the chat, with the date and time. "
    "The site administrator can read it.",
    "Chat messages and score explanations are sent to OpenAI to get an answer. "
    f"{ai.PRIVACY_NOTE}",
    "The tool is for career exploration and learning only.",
]
ABOUT_FOOTER = "Team: The Outliers. Track: Data Science. Theme: Accessible Education."
STEP_BG = "#EEF3FA"


def _outline(body, color, width):
    return _svg(f"<g fill='none' stroke='{color}' stroke-width='{width}' stroke-linecap='round' "
                f"stroke-linejoin='round'>{body}</g>", "0 0 64 64")


ABOUT_ICON = _outline("<circle cx='32' cy='32' r='28'/><path d='M32 28V46M32 18V19'/>",
                      NAVY_900, 3.5)
ABOUT_ICONS = {
    "database": _outline(
        "<ellipse cx='32' cy='14' rx='20' ry='7'/><path d='M12 14V46C12 50 21 53 32 53S52 50 52 46V14'/>"
        "<path d='M12 30C12 34 21 37 32 37S52 34 52 30'/>", "#fff", 3.5),
    "collect": _outline("<rect x='14' y='8' width='36' height='48' rx='6'/>"
                        "<path d='M22 22H42M22 30H42M22 38H42M22 46H34'/>", NAVY_900, 3),
    "clean": _outline("<path d='M44 8L30 30M26 26L40 36M26 26L12 46L28 56L40 36M20 42L18 50"
                      "M28 44L24 53M50 22V32M45 27H55M54 40V46M51 43H57'/>", NAVY_900, 3),
    "extract": _outline("<circle cx='14' cy='16' r='4'/><circle cx='14' cy='32' r='4'/>"
                        "<circle cx='14' cy='48' r='4'/><path d='M24 16H54M24 32H54M24 48H54'/>",
                        NAVY_900, 3),
    "recommend": _outline("<circle cx='30' cy='34' r='24'/><circle cx='30' cy='34' r='15'/>"
                          "<circle cx='30' cy='34' r='6'/><path d='M30 34L54 10M46 10H54V18'/>",
                          NAVY_900, 3),
    "warning": _outline("<path d='M32 8L58 54H6Z'/><path d='M32 24V38M32 46V47'/>", "#fff", 3.5),
    "shield": _outline("<path d='M32 6L54 14V30C54 44 44 54 32 58C20 54 10 44 10 30V14Z'/>"
                       "<rect x='24' y='30' width='16' height='12' rx='2'/>"
                       "<path d='M27 30V26A5 5 0 0 1 37 26V30'/>", "#fff", 3.5),
}

CSS += f"""
.st-key-about_source {{background:{TINT_CARD}; border:1px solid {TINT_BORDER}; border-radius:18px;
    padding:20px 32px; margin-top:12px;}}
.st-key-about_steps, .st-key-about_limits, .st-key-about_privacy {{background:#fff;
    border:1px solid {GREY_200}; border-radius:18px; box-shadow:0 4px 16px rgba(15,27,45,.05);}}
.st-key-about_steps {{padding:20px 28px 24px; margin-top:12px;}}
.st-key-about_limits, .st-key-about_privacy {{padding:20px 28px; margin-top:12px; height:100%;}}
[data-testid="stLayoutWrapper"]:has(> .st-key-about_limits),
[data-testid="stLayoutWrapper"]:has(> .st-key-about_privacy) {{flex:1;}}
.about-head {{display:flex; align-items:center; gap:28px;}}
.about-tile {{flex:none; border-radius:14px; background:{ICON_GRADIENT}; display:flex;
    align-items:center; justify-content:center; width:76px; height:66px;}}
.about-tile.big {{width:120px; height:80px;}}
.about-tile img {{width:44px; height:44px;}}
.about-tile.big img {{width:56px; height:56px;}}
.about-divider {{width:1px; height:64px; background:#B9C6DA; flex:none;}}
.about-head h2, .about-steps-h {{font-weight:800; color:{NAVY_900}; margin:0; padding:0 !important;}}
.about-head h2 {{font-size:20px !important;}}
.about-head p {{font-size:16px; color:{TEXT}; margin:4px 0 0;}}
.about-head p.about-note {{font-size:14px; color:{TEXT_MUTED}; padding-bottom:6px;}}
.about-head h2 a, .about-head h2 span a, .about-steps-h a, .about-steps-h span a {{display:none;}}
.about-steps-h {{font-size:24px !important; padding-bottom:14px !important;}}
.about-step {{position:relative; background:{STEP_BG}; border-radius:18px; height:170px;
    display:flex; flex-direction:column; align-items:center; justify-content:center;
    padding-top:12px;}}
.about-step img {{width:68px; height:68px;}}
.about-step b {{font-size:16px; font-weight:800; color:{NAVY_900}; margin-top:10px;
    text-align:center; line-height:1.2;}}
.about-num {{position:absolute; top:10px; left:10px; width:36px; height:36px; border-radius:50%;
    background:{BLUE_600}; color:#fff; font-size:16px; font-weight:800; display:flex;
    align-items:center; justify-content:center;}}
.about-arrow {{font-family:'Material Symbols Rounded'; font-size:28px; color:{BLUE_600};
    display:flex; justify-content:center; white-space:nowrap; line-height:1;}}
.about-list {{margin:14px 0 0 !important; padding:0 0 12px 28px; color:{TEXT};}}
.about-list li {{font-size:16px !important; line-height:1.55;}}
.about-list li::marker {{color:{NAVY_700};}}
.about-footer {{text-align:center; font-size:14px; color:{TEXT_MUTED}; margin-top:20px;}}
.st-key-about_steps [data-testid="stExpander"] {{margin-top:12px;}}
@media (max-width:1199px) {{
    .st-key-about_steps [data-testid="stHorizontalBlock"],
    .st-key-about_bottom [data-testid="stHorizontalBlock"] {{flex-direction:column;}}
    .st-key-about_steps [data-testid="stColumn"],
    .st-key-about_bottom [data-testid="stColumn"] {{width:100%; min-width:100%; flex:none;}}
    .about-arrow {{transform:rotate(90deg);}} .about-step {{height:140px;}}
    .about-step img {{width:52px; height:52px;}}
    .about-head {{gap:16px;}} .about-divider {{display:none;}}
    .about-head h2 {{font-size:24px !important;}} .about-head p {{font-size:15px;}}
    .about-tile.big {{width:64px; height:56px;}} .about-tile.big img {{width:34px; height:34px;}}
    .st-key-about_source, .st-key-about_steps, .st-key-about_limits, .st-key-about_privacy {{
        padding:16px;}}}}
"""


def icon_card(icon, heading, body_html, key, tinted=False):
    """Icon tile, divider and heading. A tinted card has its body beside the heading,
    the others below it. body_html must already be escaped."""
    big = " big" if tinted else ""
    head = (f'<div class="about-head"><span class="about-tile{big}" aria-hidden="true">'
            f'<img src="{ABOUT_ICONS[icon]}" alt=""></span><span class="about-divider"></span>'
            f'<div><h2>{html.escape(heading)}</h2>{body_html if tinted else ""}</div></div>')
    with st.container(key=f"about_{key}"):
        st.markdown(head + ("" if tinted else body_html), unsafe_allow_html=True)


def bullet_list(items):
    rows = "".join(f"<li>{html.escape(item)}</li>" for item in items)
    return f'<ul class="about-list">{rows}</ul>'


def data_source_card():
    """Source sentence, dataset link and what is showing now. Works even with no data."""
    name, url = ABOUT_SOURCE_LINK
    note = (f'<a href="{url}" target="_blank" rel="noopener">{name}</a>: the app loads the live '
            "file, keeps it for 24 hours, and uses a saved copy if that fails.")
    try:
        _, source, when = data.load_jobs()
        note += f" Currently showing: {html.escape(source)}, {html.escape(when)}."
    except Exception:  # this page must not fail because the data is down
        pass
    icon_card("database", ABOUT_SOURCE_HEADING,
              f'<p>{html.escape(ABOUT_SOURCE_TEXT)}</p><p class="about-note">{note}</p>',
              "source", tinted=True)


def method_details(items):
    with st.expander(ABOUT_METHOD_TITLE):
        st.markdown("\n".join(f"- {item}" for item in items))


def steps_flow(steps):
    """'How It Works': four tiles with arrows, then the method in a closed expander."""
    with st.container(key="about_steps"):
        spoken = "".join(f"<li>{html.escape(label)}: {html.escape(text)}</li>"
                         for _, _, label, text in steps)
        st.markdown(f'<h2 class="about-steps-h">{ABOUT_STEPS_HEADING}</h2>'
                    f'<ol class="sr-only">{spoken}</ol>', unsafe_allow_html=True)
        columns = st.columns([1, 0.18] * (len(steps) - 1) + [1], vertical_alignment="center")
        for position, (number, icon, label, text) in enumerate(steps):
            columns[position * 2].markdown(
                f'<div class="about-step" title="{html.escape(text)}" aria-hidden="true">'
                f'<span class="about-num">{number}</span><img src="{ABOUT_ICONS[icon]}" alt="">'
                f"<b>{html.escape(label)}</b></div>", unsafe_allow_html=True)
            if position:
                columns[position * 2 - 1].markdown(
                    '<div class="about-arrow" aria-hidden="true">arrow_forward</div>',
                    unsafe_allow_html=True)
        method_details(ABOUT_METHOD)


def chat_context():
    """Public app content for the chatbot: pages, method, skill counts and open jobs.
    Never includes the student's profile or unverified resources."""
    pages = ", ".join(item[0] for item in NAV)
    pages += f", {ASSISTANT_LABEL} (floating button, bottom right of every page)"
    parts = [f"APP PAGES: {pages}",
             "METHOD:\n" + "\n".join(ABOUT_METHOD),
             "LIMITATIONS:\n" + "\n".join(ABOUT_LIMITS),
             "PRIVACY:\n" + "\n".join(ABOUT_PRIVACY)]
    try:
        jobs, source, when = jobs_with_skills()
    except Exception:  # the chat still works without job data
        return "\n\n".join(parts)
    parts.append(f"DATA SOURCE: {source}, {when}")
    parts.append("Skill counts include closed and internal postings.")
    for level in ["All levels", *data.EARLY_LEVELS]:
        table, total = data.skill_demand(jobs, level)
        rows = "; ".join(f"{row.Skill} {row.Postings} ({row.Percent}%)"
                         for row in table.head(10).itertuples())
        parts.append(f"TOP SKILLS, {level} ({total} postings): {rows}")
    open_jobs = data.filter_jobs(data.job_board_filter(jobs))
    lines = [" | ".join([row["Business Title"], row["Agency"], row["Career Level"],
                         data.format_salary(row["Salary Range From"], row["Salary Range To"],
                                            row["Salary Frequency"]),
                         "closes " + data.format_closing(row["Post Until"])])
             for _, row in open_jobs.iterrows()]
    parts.append(f"OPEN JOB BOARD JOBS ({len(lines)}):\n" + "\n".join(lines))
    return "\n\n".join(parts)


ADMIN_PORTAL = "Super Admin Portal"
ADMIN_BADGE = "Super Admin"
ADMIN_AVATAR = "SA"
ADMIN_DASH_TITLE = "Dashboard"
ADMIN_DASH_SUBTITLE = "System overview, job data, and resource status."
ADMIN_RANGES = {"Last 7 Days": 7, "Last 30 Days": 30, "Last 90 Days": 90, "All time": None}
ADMIN_DEFAULT_RANGE = "Last 30 Days"
ADMIN_KPIS = [  # (key, icon, label, tint)
    ("postings", "group", "Job Postings", "blue"),
    ("open", "person", "Open for Students", "teal"),
    ("resources", "menu_book", "Resources", "blue"),
    ("skills", "layers", "Skill Mentions", "blue"),
]
ADMIN_LINE_TITLE = "New Job Postings"
ADMIN_DONUT_TITLE = "Resources by Type"
ADMIN_DONUT_CENTER = "Total Resources"
ADMIN_SKILLS_TITLE = "Skills Dashboard"
ADMIN_HEALTH_TITLE = "Data Health"
ADMIN_ACTIONS_TITLE = "Quick Actions"
ADMIN_NO_JOBS = "Job data is unavailable."
ADMIN_NO_SKILLS = "No skills found in this range."
ADMIN_LOGOUT_NOTE = "Saved changes are kept. On the online app, download them first."
ADMIN_RESOURCES_PAGE = "pages/9_Admin_Resources.py"
ADMIN_ACTIONS = [  # (key, icon, label, page or "download")
    ("download", "download", "Download CSV", "download"),
    ("resources", "menu_book", "Manage Resources", ADMIN_RESOURCES_PAGE),
    ("logs", "history", "Download Logs", "logs"),
]
ADMIN_NAV = [  # admin sidebar only, never in the public NAV
    ("Dashboard", "pages/7_Admin.py", "home"),
    ("Resources", ADMIN_RESOURCES_PAGE, "menu_book"),
]
DONUT_COLORS = [BLUE_600, TEAL_600, "#F5A524", "#9B7BEA"]
SIDEBAR_WAVE = _svg(f"<path d='M0 60Q75 0 150 50T300 30V140H0Z' fill='{NAVY_700}'/>", "0 0 300 140")

CSS += f"""
[data-testid="stSidebar"] {{background:{NAVY_900} url("{SIDEBAR_WAVE}") no-repeat bottom/100% auto;}}
[data-testid="stSidebar"] a p, [data-testid="stSidebar"] a span,
[data-testid="stSidebar"] button[kind="headerNoPadding"],
[data-testid="stSidebar"] [data-testid="stSidebarCollapseButton"] span {{color:#fff !important;}}
[data-testid="stSidebar"] a:hover {{background:{NAVY_700};}}
.st-key-nav_active a, .st-key-nav_active a:hover {{background:{BLUE_600} !important;
    border-radius:12px;}}
.adm-logo {{display:flex; justify-content:center; background:#fff; border-radius:12px; padding:8px;
    margin-bottom:12px;}}
.adm-badge {{display:flex; align-items:center; justify-content:center; gap:10px; margin:0 auto 12px;
    width:85%; padding:8px 0; border:1.5px solid rgba(255,255,255,.6); border-radius:10px;
    color:#fff; font-weight:600; font-size:18px;}}
.adm-badge .ic, .adm-ic {{font-family:'Material Symbols Rounded';}}
.adm-badge .ic {{font-size:24px;}}
.st-key-adm_bar {{background:#fff; border-bottom:1px solid {GREY_200}; padding:8px 20px;
    margin-bottom:12px;}}
.adm-portal {{font-size:28px; font-weight:800; color:{NAVY_900};}}
.st-key-adm_bell button, .st-key-adm_bell_dot button {{border:0; background:transparent;
    position:relative;}}
.st-key-adm_bell_dot button::after {{content:""; position:absolute; top:6px; right:8px; width:10px;
    height:10px; border-radius:50%; background:#E5484D;}}
.st-key-adm_user button {{border:0; background:transparent;}}
.st-key-adm_user button::before {{content:"{ADMIN_AVATAR}"; width:44px; height:44px; flex:none;
    margin-right:10px; border-radius:50%; background:{NAVY_900}; color:#fff; font-weight:800;
    display:inline-flex; align-items:center; justify-content:center;}}
.adm-title {{display:flex; align-items:center; gap:20px;}}
.adm-title .tile {{width:76px; height:76px; flex:none; border-radius:14px; background:{ICON_GRADIENT};
    color:#fff; font-size:40px; display:flex; align-items:center; justify-content:center;}}
.adm-title h1 {{font-size:40px; font-weight:800; color:{NAVY_900}; margin:0; padding:0;}}
.adm-title p {{font-size:18px; color:{TEXT_MUTED}; margin:0;}}
.adm-kpi {{display:flex; align-items:center; gap:14px; padding:14px 16px; border-radius:16px;
    border:1px solid {TINT_BORDER}; min-height:108px; margin-top:8px;}}
.adm-kpi.tint-blue {{background:{TINT_CARD};}}
.adm-kpi.tint-teal {{background:#E8F7F1; border-color:#CDEDE0;}}
.adm-kpi-ic {{font-size:32px; color:{NAVY_900}; width:60px; height:60px; flex:none; border-radius:50%;
    background:rgba(31,111,229,.12); display:flex; align-items:center; justify-content:center;}}
.adm-kpi p {{font-size:16px; color:{NAVY_900}; margin:0;}}
.adm-kpi b {{font-size:30px; color:{NAVY_900};}}
.adm-trend {{margin-left:auto; font-size:15px; font-weight:600; text-align:right;}}
.adm-trend.up {{color:#1E8E4E;}} .adm-trend.flat {{color:{TEXT_MUTED};}} .adm-trend.down {{color:#C0392B;}}
[class*="st-key-adm_card"] {{background:#fff; border:1px solid {GREY_200}; border-radius:16px;
    padding:16px 22px; box-shadow:0 4px 16px rgba(15,27,45,.05); height:100%; margin-top:12px;}}
[data-testid="stLayoutWrapper"]:has(> [class*="st-key-adm_card"]) {{flex:1;}}
.adm-card-h {{font-size:22px !important; font-weight:800; color:{NAVY_900}; margin:0;
    padding:0 0 8px !important;}}
.adm-card-h span {{font-weight:400;}}
.adm-card-h a, .adm-title h1 a, .adm-card-h span a, .adm-title h1 span a {{display:none;}}
.adm-donut {{display:block; margin:0 auto; width:100%; max-width:220px;}}
.adm-legend div {{display:flex; align-items:center; gap:14px; padding:8px 0;
    border-bottom:1px solid {GREY_200}; font-size:16px;}}
.adm-legend i {{width:18px; height:18px; border-radius:4px;}}
.adm-legend b {{margin-left:auto; font-weight:500;}}
.adm-bar {{display:grid; grid-template-columns:110px 1fr 48px; gap:12px; align-items:center;
    margin:12px 0; font-size:15px;}}
.adm-bar > span:first-child {{text-align:right;}}
.adm-bar .track {{height:18px; border-radius:999px; background:#E8EEF8;}}
.adm-bar .fill {{display:block; height:100%; border-radius:999px;
    background:linear-gradient(90deg,{BLUE_600},#3D8BFF);}}
.adm-row {{display:grid; grid-template-columns:30px 1fr auto 90px; gap:10px; align-items:center;
    padding:11px 0; border-bottom:1px solid {GREY_200}; font-size:15px;}}
.adm-row .adm-ic {{font-size:24px; color:{NAVY_900};}}
.adm-row small {{text-align:right; font-size:13px; color:{TEXT_MUTED};}}
.adm-row small.warn {{color:#8A5300; font-weight:700;}}
[class*="st-key-adm_act"] a, [class*="st-key-adm_act"] button {{height:120px; width:100%;
    flex-direction:column; justify-content:center; gap:8px; background:#F3F7FD;
    border:1px solid {GREY_200}; border-radius:14px; text-align:center;}}
[class*="st-key-adm_act"] a p, [class*="st-key-adm_act"] button p {{font-size:16px;
    color:{NAVY_900}; white-space:normal;}}
[class*="st-key-adm_act"] [data-testid="stIconMaterial"] {{font-size:32px; color:{BLUE_600};}}
@media (max-width:1199px) {{
    .adm-kpi b {{font-size:26px;}} .adm-portal {{font-size:22px;}}
    .st-key-adm_kpis [data-testid="stHorizontalBlock"],
    .st-key-adm_charts > [data-testid="stLayoutWrapper"] > [data-testid="stHorizontalBlock"],
    .st-key-adm_bottom > [data-testid="stLayoutWrapper"] > [data-testid="stHorizontalBlock"] {{
        flex-wrap:wrap;}}
    .st-key-adm_kpis [data-testid="stColumn"] {{min-width:45%;}}
    .st-key-adm_charts > [data-testid="stLayoutWrapper"] > [data-testid="stHorizontalBlock"]
        > [data-testid="stColumn"],
    .st-key-adm_bottom > [data-testid="stLayoutWrapper"] > [data-testid="stHorizontalBlock"]
        > [data-testid="stColumn"] {{min-width:320px;}}}}
@media (max-width:767px) {{
    .adm-portal {{font-size:18px;}} .adm-bar {{grid-template-columns:80px 1fr 44px;}}
    .st-key-adm_kpis [data-testid="stColumn"] {{min-width:100%;}}
    .st-key-adm_user button p {{display:none;}}}}
"""

# Added on admin pages only: no footer, and the portal header becomes a sticky navbar.
ADMIN_SHELL_CSS = f"""
[data-testid="stMainBlockContainer"]::after {{content:none;}}
[data-testid="stMainBlockContainer"] {{padding-bottom:2rem;}}
/* Streamlit's header stays only for the button that reopens the sidebar. */
[data-testid="stHeader"] {{background:transparent; pointer-events:none;}}
[data-testid="stExpandSidebarButton"] {{pointer-events:auto;}}
[data-testid="stToolbarActions"], [data-testid="stAppDeployButton"],
[data-testid="stMainMenu"] {{display:none;}}
[data-testid="stLayoutWrapper"]:has(> .st-key-adm_bar) {{position:sticky; top:0; z-index:998;
    background:{BG}; padding:8px 0;}}
.st-key-adm_bar {{border:1px solid {GREY_200}; border-radius:16px; padding:10px 20px; min-height:76px;
    justify-content:center; box-shadow:0 4px 16px rgba(15,27,45,.08); margin-bottom:0;}}
.stApp:has([data-testid="stExpandSidebarButton"]) .st-key-adm_bar {{padding-left:64px;}}
.adm-portal {{font-size:22px;}}
"""


def _admin_log_out():
    for name in ("is_admin", "admin_table", "admin_message"):
        st.session_state.pop(name, None)


def admin_resources():
    """The session copy with unsaved edits if there is one, otherwise the file."""
    table = st.session_state.get("admin_table")
    return data.read_table("resources.csv") if table is None else table


def render_admin_shell(active):
    """Guard, page config, styles, admin sidebar and portal header. Call first."""
    st.set_page_config(page_title=f"{active} | {ADMIN_BADGE}", layout="wide")
    if not st.session_state.get("is_admin"):
        st.switch_page("pages/8_Login.py")
    st.markdown(f"<style>{CSS}{ADMIN_SHELL_CSS}</style>", unsafe_allow_html=True)
    with st.sidebar:
        st.markdown(f'<div class="adm-logo">{logo_html()}</div>'
                    '<div class="adm-badge"><span class="ic" aria-hidden="true">workspace_premium'
                    f'</span>{ADMIN_BADGE}</div>', unsafe_allow_html=True)
        for label, page, icon in ADMIN_NAV:
            with st.container(key="nav_active" if label == active else f"nav_{icon}"):
                st.page_link(page, label=label, icon=f":material/{icon}:")
    _admin_header()


def _admin_header():
    resources = admin_resources()
    waiting = len(resources) - len(data.verified_only(resources))
    with st.container(key="adm_bar"):
        title, bell, user = st.columns([0.68, 0.08, 0.24], vertical_alignment="center")
        title.markdown(f'<div class="adm-portal">{ADMIN_PORTAL}</div>', unsafe_allow_html=True)
        with bell.container(key="adm_bell_dot" if waiting else "adm_bell"):
            with st.popover("", icon=":material/notifications:",
                            help="Resources needing verification"):
                st.write(f"{waiting} resources need verification")
                st.page_link(ADMIN_RESOURCES_PAGE, label="Open Resources")
        with user.container(key="adm_user"):
            with st.popover(ADMIN_BADGE, help="Account menu"):
                st.caption(ADMIN_LOGOUT_NOTE)
                if st.button("Log out", on_click=_admin_log_out):
                    st.switch_page("pages/8_Login.py")


def admin_title_row(title, subtitle):
    """Icon tile, page title and date range. Returns the range in days (None = all)."""
    left, right = st.columns([0.76, 0.24], vertical_alignment="center")
    left.markdown(f'<div class="adm-title"><span class="tile adm-ic" aria-hidden="true">layers</span>'
                  f'<div><h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p></div></div>',
                  unsafe_allow_html=True)
    label = right.selectbox("Date range", list(ADMIN_RANGES), key="admin_range",
                            index=list(ADMIN_RANGES).index(ADMIN_DEFAULT_RANGE),
                            label_visibility="collapsed")
    return ADMIN_RANGES[label]


def _card_heading(title, note=""):
    extra = f" <span>({html.escape(note)})</span>" if note else ""
    st.markdown(f'<h2 class="adm-card-h">{html.escape(title)}{extra}</h2>', unsafe_allow_html=True)


def _trend_badge(trend):
    if not trend:
        return "flat", "—" if trend is None else "— 0%"
    if trend > 0:
        return "up", f"↑ +{trend:,}%"
    return "down", f"↓ −{-trend:,}%"


def kpi_row(kpis, days):
    with st.container(key="adm_kpis"):
        for column, (key, icon, label, tint) in zip(st.columns(4, gap="medium"), ADMIN_KPIS):
            value, extra = kpis.get(key, (None, None))
            if key == "resources":
                style, text = "flat", f"{extra} verified"
            elif value is None:
                style, text = "flat", ADMIN_NO_JOBS
            elif days is None:
                style, text = "flat", ""
            else:
                style, text = _trend_badge(extra)
            number = "—" if value is None else f"{value:,}"
            column.markdown(
                f'<div class="adm-kpi tint-{tint}"><span class="adm-kpi-ic adm-ic" aria-hidden="true">'
                f'{icon}</span><div><p>{label}</p><b>{number}</b></div>'
                f'<span class="adm-trend {style}">{text}</span></div>', unsafe_allow_html=True)


def line_card(series, days):
    """Daily new postings. series is None when job data is unavailable."""
    label = next(name for name, value in ADMIN_RANGES.items() if value == days)
    _card_heading(ADMIN_LINE_TITLE, label)
    if series is None:
        st.info(ADMIN_NO_JOBS)
        return
    dates, counts = series.index, series.values
    figure = Figure(figsize=(8, 3.2), dpi=150)
    figure.patch.set_alpha(0)
    axes = figure.subplots()
    axes.patch.set_alpha(0)
    axes.plot(dates, counts, color=BLUE_600, linewidth=2.5)
    axes.fill_between(dates, counts, color=BLUE_600, alpha=0.12)
    axes.plot(dates[-1], counts[-1], "o", markersize=7, color=BLUE_600, markeredgecolor="white")
    axes.annotate(f"{counts[-1]:,}", (dates[-1], counts[-1]), xytext=(0, 10),
                  textcoords="offset points", ha="center", color="white", fontsize=11,
                  fontweight="bold", bbox={"boxstyle": "round", "fc": BLUE_600, "ec": BLUE_600})
    axes.set_ylim(0, max(counts.max() * 1.2, 1))
    axes.yaxis.set_major_locator(MaxNLocator(nbins=4, integer=True))
    ticks = dates[::max(len(dates) // 7, 1)]
    year = len(dates) > 120
    axes.set_xticks(ticks, [f"{d:%b} {d:%y}" if year else f"{d:%b} {d.day}" for d in ticks])
    axes.tick_params(labelsize=10, labelcolor=TEXT, length=0)
    axes.grid(color=GREY_200)
    axes.spines[["top", "right"]].set_visible(False)
    axes.spines[["left", "bottom"]].set_color("#8A94A6")
    figure.tight_layout()
    show_chart(figure)
    rows = "".join(f"<tr><td>{d:%Y-%m-%d}</td><td>{n}</td></tr>" for d, n in series.items())
    st.markdown(f'<div class="sr-only"><table><caption>New job postings per day</caption>'
                f'{rows}</table></div>', unsafe_allow_html=True)


def donut_card(table):
    _card_heading(ADMIN_DONUT_TITLE)
    total = int(table["count"].sum())
    chart, legend = st.columns([1, 1], vertical_alignment="center")
    if total:
        figure = Figure(figsize=(3, 3), dpi=150)
        figure.patch.set_alpha(0)
        axes = figure.subplots()
        axes.pie(table["count"], colors=DONUT_COLORS, startangle=90, counterclock=False,
                 wedgeprops={"width": 0.32, "edgecolor": "white", "linewidth": 2})
        axes.text(0, 0.1, f"{total:,}", ha="center", va="center", fontsize=22,
                  fontweight="bold", color=NAVY_900)
        axes.text(0, -0.2, ADMIN_DONUT_CENTER, ha="center", va="center", fontsize=9, color=TEXT)
        figure.tight_layout(pad=0)
        chart.pyplot(figure, width="stretch")
    rows = "".join(
        f'<div title="{row.count_} resources"><i style="background:{color}"></i>{row.group}'
        f'<b>{row.percent}%</b></div>'
        for color, row in zip(DONUT_COLORS, table.rename(columns={"count": "count_"}).itertuples()))
    legend.markdown(f'<div class="adm-legend">{rows}</div>', unsafe_allow_html=True)


def skill_bars(table):
    """Top skills as HTML bars. table is None when job data is unavailable."""
    _card_heading(ADMIN_SKILLS_TITLE)
    if table is None or table.empty:
        st.info(ADMIN_NO_JOBS if table is None else ADMIN_NO_SKILLS)
        return
    most = table["Postings"].max()
    rows = "".join(
        f'<div class="adm-bar"><span>{html.escape(row.Skill)}</span><span class="track">'
        f'<span class="fill" style="width:{100 * row.Postings / most:.0f}%"></span></span>'
        f'<span>{row.Postings:,}</span></div>' for row in table.itertuples())
    st.markdown(rows, unsafe_allow_html=True)


def health_rows(rows):
    _card_heading(ADMIN_HEALTH_TITLE)
    body = "".join(
        f'<div class="adm-row"><span class="adm-ic" aria-hidden="true">{icon}</span>'
        f'<span>{label}</span><b>{_safe(value)}</b>'
        f'<small class="{"warn" if warn else ""}">{_safe(note)}</small></div>'
        for icon, label, value, note, warn in rows)
    st.markdown(body, unsafe_allow_html=True)


def quick_actions(resources):
    _card_heading(ADMIN_ACTIONS_TITLE)
    for column, (key, icon, label, target) in zip(st.columns(len(ADMIN_ACTIONS), gap="small"),
                                                  ADMIN_ACTIONS):
        with column.container(key=f"adm_act_{key}"):
            if target == "download":
                st.download_button(label, data.resources_csv(resources), file_name="resources.csv",
                                   mime="text/csv", icon=f":material/{icon}:", width="stretch")
            elif target == "logs":
                st.download_button(label, logs.as_csv(), file_name="logs.csv",
                                   mime="text/csv", icon=f":material/{icon}:", width="stretch")
            else:
                st.page_link(target, label=label, icon=f":material/{icon}:")
