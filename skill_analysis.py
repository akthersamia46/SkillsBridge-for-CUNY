# Skills Bridge for CUNY
# Updated by: Nitasha Khan
"""Builds data/skills.csv and data/paths.csv from data/nyc_jobs.csv.

Run from the project folder: python notebooks/skill_analysis.py
Path names, descriptions, interests and title patterns are written by hand and
need the owner's approval. Required skills come from the posting counts.
"""
import collections
import csv
import re

csv.field_size_limit(10**8)
TEXT_COLUMNS = ("Job Description", "Minimum Qual Requirements", "Preferred Skills")

SKILLS = [
    ('Python', 'Programming', r"\bpython\b"),
    ('R', 'Programming', r"\bR programming\b|\bR,|\bRStudio\b|(?-i:\b(?:SAS|Python|SQL|Stata),? (?:and |or )?R\b)"),
    ('SQL', 'Programming', r"\bsql\b"),
    ('Java', 'Programming', r"\bjava\b"),
    ('JavaScript', 'Programming', r"\bjavascript\b|\bnode\.js\b|\breact(?:\.js|js)\b"),
    ('C#/.NET', 'Programming', r"\bc#|(?<![\w])\.net\b"),
    ('HTML/CSS', 'Web', r"\bhtml5?\b|\bcss3?\b"),
    ('Excel', 'Data', r"\bexcel\b(?! (?:in|at|as)\b)"),
    ('Data Analysis', 'Data', r"\bdata analy(?:sis|tics|ze|zing)\b|\banaly(?:ze|zing|sis of) data\b"),
    ('Statistics', 'Data', r"\bstatistic(?:s|al)\b"),
    ('Data Visualization', 'Data', r"\bdata visuali[sz]ation\b|\btableau\b|\bpower ?bi\b|\bdashboards?\b"),
    ('Database Management', 'Data', r"\bdatabase (?:management|administration|design|development)\b|\b(?:manag|maintain|design|develop|build|quer)\w* (?:\w+ )?databases?\b|\brelational databases?\b"),
    ('GIS', 'Data', r"\bgis\b|\barcgis\b|\bgeographic information system"),
    ('Machine Learning/AI', 'Data', r"\bmachine learning\b|\bartificial intelligence\b"),
    ('Cybersecurity', 'IT', r"\bcyber ?security\b|\binformation security\b"),
    ('Networking', 'IT', r"\bnetwork (?:administration|engineering|infrastructure|security)\b|\bTCP/IP\b|\bfirewalls?\b|\brouters?\b"),
    ('Cloud Computing', 'IT', r"\bcloud (?:computing|platform|services|infrastructure|environment)|\bAWS\b|\bazure\b"),
    ('Technical Support', 'IT', r"\btechnical support\b|\bhelp ?desk\b"),
    ('Linux/Unix', 'IT', r"\blinux\b|\bunix\b"),
    ('Software Development', 'IT', r"\bsoftware (?:development|engineering)\b|\bapplication development\b"),
    ('AutoCAD', 'Engineering', r"\bautocad\b|\bcomputer[- ]aided design\b"),
    ('Engineering Design', 'Engineering', r"\bengineering design\b|\bdesign drawings\b|\bblueprints?\b"),
    ('Construction Management', 'Engineering', r"\bconstruction (?:management|projects?|inspection)\b"),
    ('Environmental Science', 'Science', r"\benvironmental (?:science|sciences|engineering|compliance|review|sampling|assessments?|regulations)\b"),
    ('Laboratory Skills', 'Science', r"\blaborator(?:y|ies)\b"),
    ('Public Health', 'Science', r"\bepidemiolog\w*|\b(?:degree|master.?s|experience|background|coursework) (?:in |of )?public health\b|\bpublic health (?:research|practice|surveillance|data|interventions?)\b"),
    ('Research', 'Common', r"\bresearch\b"),
    ('Communication', 'Common', r"\bcommunicat(?:e|ion|ions|ing)\b"),
    ('Writing', 'Common', r"\bwriting\b|\bwritten\b|\breport preparation\b"),
    ('Teamwork', 'Common', r"\bteam ?work\b|\bcollaborat\w+|\bteam player\b"),
    ('Problem Solving', 'Common', r"\bproblem[- ]solving\b|\bsolve problems\b"),
    ('Organization', 'Common', r"\borganizational (?:skills|abilit)|\bmultitask\w*|\bmulti-task\w*"),
    ('Time Management', 'Common', r"\btime management\b|\bmeet(?:ing)? deadlines\b|\bprioriti[sz]e\b"),
    ('Customer Service', 'Common', r"\bcustomer service\b"),
    ('Project Management', 'Business', r"\bproject manag\w+"),
    ('Budgeting/Finance', 'Business', r"\bbudget(?:s|ing|ary)?\b|\bfinancial analysis\b"),
    ('Accounting', 'Business', r"\baccounting\b"),
    ('Microsoft Office', 'Common', r"\bmicrosoft office\b|\bms office\b|\bmicrosoft (?:word|powerpoint|outlook)\b"),
    ('Presentation', 'Common', r"\bpresentations?\b|\bpowerpoint\b"),
]

# path: (description, interests, job title pattern)
PATHS = {
    "Data and Analytics": (
        "Turn data into findings that guide city programs.",
        "data;numbers;research;policy",
        r"(?i)data|analytics|statistic|(?:data|research|policy|intelligence) analyst"),
    "Software, IT and Cybersecurity": (
        "Build, run and protect the technology city agencies rely on.",
        "coding;computers;networks;security",
        r"IT(?!.*Counsel)|(?i:developer|software|programmer|cyber|help ?desk|information (?:security|technology)|(?:network|systems?) (?:administrator|engineer|analyst)|security analyst)"),
    "Engineering and Architecture": (
        "Design, review and oversee buildings and infrastructure.",
        "design;construction;infrastructure;buildings",
        r"(?i)(?:civil|electrical|mechanical|structural|energy|chemical|environmental|project) engineer|engineer-in-charge|architect"),
    "Public Health and Science": (
        "Protect health and the environment through science and fieldwork.",
        "health;science;environment;laboratory",
        r"(?i)epidemiolog|public health|scientist|laboratory|chemist|environmental"),
    "Business, Finance and Project Management": (
        "Plan budgets, manage contracts and lead projects.",
        "business;finance;budgets;planning",
        r"(?i)budget|financ|accountant|accounting|project manager|procurement|business analyst"),
}

MIN_SHARE = 0.15   # skill appears in at least 15% of the path's postings
MIN_LIFT = 1.3     # and at least 1.3 times as often as in all postings
MAX_SKILLS = 8


def load_jobs():
    """One row per Job ID, preferring the External posting."""
    jobs = {}
    with open("data/nyc_jobs.csv", encoding="utf-8-sig", newline="") as file:
        for row in csv.DictReader(file):
            if row["Job ID"] not in jobs or row["Posting Type"] == "External":
                jobs[row["Job ID"]] = row
    return list(jobs.values())


def find_skills(job):
    text = " ".join(job[column] for column in TEXT_COLUMNS)
    return {name for name, _, pattern in SKILLS if re.search(pattern, text, re.I)}


def pick_skills(group, totals, job_count):
    """Skills typical of a group of jobs, most frequent first."""
    counts = collections.Counter(skill for skills in group for skill in skills)
    picked = []
    for skill, count in counts.most_common():
        share = count / len(group)
        lift = share / (totals[skill] / job_count)
        if share >= MIN_SHARE and lift >= MIN_LIFT:
            picked.append((skill, round(share * 100), round(lift, 1)))
    return picked[:MAX_SKILLS]


def adjust(path, picked):
    """Manual correction: SQL replaces Environmental Science in the data path."""
    if path != "Data and Analytics":
        return picked
    return [("SQL", "manual", "") if item[0] == "Environmental Science" else item for item in picked]


def write_csv(path, header, rows):
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)


def main():
    jobs = load_jobs()
    found = [find_skills(job) for job in jobs]
    totals = collections.Counter(skill for skills in found for skill in skills)
    print("jobs", len(jobs), "| no skill found", sum(not skills for skills in found))
    print("postings per skill:", totals.most_common())

    path_rows = []
    for path, (description, interests, title_pattern) in PATHS.items():
        matches = [i for i, job in enumerate(jobs)
                   if re.search(title_pattern, job["Business Title"])]
        picked = pick_skills([found[i] for i in matches], totals, len(jobs))
        picked = adjust(path, picked)
        early = sum(jobs[i]["Career Level"] in ("Student", "Entry-Level") for i in matches)
        print(f"\n{path}: {len(matches)} jobs, {early} student/entry")
        print("  (skill, % of path jobs, times the average):", picked)
        print("  sample titles:", [jobs[i]["Business Title"] for i in matches[:6]])
        path_rows.append((path, description, interests, ";".join(s for s, _, _ in picked)))

    write_csv("data/skills.csv", ("skill", "category", "pattern"), SKILLS)
    write_csv("data/paths.csv", ("path", "description", "interests", "required_skills"), path_rows)


if __name__ == "__main__":
    main()
