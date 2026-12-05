# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Anonymous usage log: pages opened and chat questions. No names, IDs or profiles."""
import csv
import io
import re
from datetime import datetime, timezone
from pathlib import Path

LOG_PATH = Path(__file__).resolve().parent.parent / "data" / "logs.csv"
COLUMNS = ["time_utc", "event", "page", "question"]
EMAIL = re.compile(r"\S+@\S+\.\S+")
LONG_NUMBER = re.compile(r"\+?\d[\d\s().-]{5,}\d")  # phone and ID numbers


def clean(text):
    """Hide emails and long numbers, and stop spreadsheets reading text as a formula."""
    text = LONG_NUMBER.sub("[number]", EMAIL.sub("[email]", " ".join(text.split())))
    return f"'{text}" if text.startswith(("=", "+", "-", "@")) else text


def record(event, page, question=""):
    """Add one row. A logging problem must never break a page."""
    try:
        is_new = not LOG_PATH.exists()
        with LOG_PATH.open("a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            if is_new:
                writer.writerow(COLUMNS)
            when = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
            writer.writerow([when, event, page, clean(question)])
    except OSError:
        pass


def as_csv():
    """The whole log for download; only the header row when nothing is logged yet."""
    if LOG_PATH.exists():
        return LOG_PATH.read_bytes()
    buffer = io.StringIO()
    csv.writer(buffer).writerow(COLUMNS)
    return buffer.getvalue().encode("utf-8")
