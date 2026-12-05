# Skills Bridge for CUNY: Build Plan

Updated by: Nitasha Khan, 5 December 2026

## 1. Overview

**Problem:** CUNY students lack one trusted place to discover free tools, certified courses and opportunities, and to choose which skills to learn.

**Solution:** A web app that shows in-demand skills from NYC government job postings, recommends a path, points to free resources and shows matching jobs.

**Team:** The Outliers. **Track:** Data Science. **Theme:** Accessible Education.

## 2. Example users

| User | Question | Feature |
|---|---|---|
| Student A | Do I have to buy this tool? | Free Resources |
| Student B | Do I have to pay to learn this skill? | Free Resources |
| Student C | Which path should I choose? | Find My Path |

## 3. Decisions

| Area | Decision |
|---|---|
| Framework | Streamlit on Streamlit Community Cloud |
| Login | None for students; one superadmin username and password for resource verification |
| Data | Live NYC Open Data, with a saved CSV as backup |
| Skill scope | STEM plus common skills (30 to 40) |
| Storage | CSV files only, no database |
| Inputs | Major, interests, current skills, optional college |
| AI | Local scoring; OpenAI explains and powers the chatbot |
| Job Board | Smart: match score and missing skills |
| Resources | Hand-checked CSV (about 20 to start) |

## 4. Pages

| Page | Contents | Priority |
|---|---|---|
| Home | Problem, examples, start button | Must |
| Find My Path | Form, 2 to 3 recommended paths from 5 to 6, scores, missing skills | Must |
| In-Demand Skills | Chart and table, filter by career level | Must |
| Free Resources | Search and filters, eligibility, official link, last-verified date | Must |
| Job Board | Search, filters, match score, missing skills, how to apply | Should |
| AI Assistant | Floating button at the bottom right of every page; pop-up chat about paths, skills and listed resources | Should |
| About and Ethics | Data source, method, limitations, privacy | Must |

| Admin | Superadmin only: dashboard of job data, skills and resource status; a separate page to review, edit and verify resources and download `resources.csv` | Should |

**Priority:** free tools and courses come first; internships and jobs come second.

- Find My Path shows, in order: recommended paths (each card's View Free Courses button opens Free Resources, filtered to free resources for that path's missing skills, most relevant first), top 3 matching internships, top 3 matching entry-level jobs.
- Home puts the free-learning card first and shows up to 3 verified free resources (the section is hidden until one is verified).
- Internship means Career Level "Student", or "intern" or "internship" in the title. Both lists are NYC government postings only.

**Navigation:** one top navbar on every public page (logo, Home, Find My Path, Skills, Resources, Jobs, About, and a Share Feedback button that opens the team's Google Form in a new tab; link TO CONFIRM). Public pages have no sidebar.

**Superadmin**

- One superadmin, no user accounts and no database.
- A login page asks for a username and password and then opens the superadmin page. Both are kept only in Streamlit Secrets, never in code or GitHub. With either one missing, nobody can sign in.
- The dashboard shows only numbers computed from the job data and `resources.csv`. The only usage tracking is an anonymous log (`data/logs.csv`, never committed) of pages opened and chat questions on public pages, with date and time. The superadmin downloads it from the dashboard; it can be lost when Streamlit Community Cloud restarts.
- The superadmin checks the official link, corrects the row and sets the last-verified date.
- Save writes `data/resources.csv` directly. For the online app, the superadmin also downloads and commits it, because files edited on Streamlit Community Cloud are not kept.
- Sample resource rows are labelled "SAMPLE" and disappear once a real resource is verified.

**User journey:** Profile → Path → Missing skills → Free resources → Jobs → Apply on the official site

## 5. Data

**Source:** [Jobs NYC Postings](https://data.cityofnewyork.us/City-Government/Jobs-NYC-Postings/kpav-sd4t/about_data)

**CSV download:** https://data.cityofnewyork.us/api/views/kpav-sd4t/rows.csv?accessType=DOWNLOAD

**Loading:** try live data and cache it for 24 hours. If it fails or the columns do not match, load `nyc_jobs.csv`. Show the source and date.

**Cleaning:**

1. Standardize text and parse dates.
2. Treat a zero starting salary as missing.
3. Remove identical rows and keep one row per Job ID.
4. Merge duplicates **before** filling blanks with "Not provided".
5. Keep pay frequencies separate.

**Job Board filter:** Student and Entry-Level, open to external applicants, closing date not passed.

| File | Columns |
|---|---|
| `nyc_jobs.csv` | Original dataset columns |
| `skills.csv` | skill, category, pattern |
| `paths.csv` | path, description, interests, required_skills |
| `resources.csv` | name, type, skills, cost, certificate, eligibility, college, official_link, last_verified |

## 6. Matching

1. Extract skills from Job Description, Minimum Qual Requirements and Preferred Skills.
2. **Skill overlap:** matched required skills ÷ all required skills.
3. **Text similarity:** TF-IDF and cosine similarity between the student's profile and the job or path.
4. **Starting score:** 60% skill overlap + 40% text similarity. Adjust after testing.
   - **Career paths on Find My Path:** the 40% part is the probability from a Logistic Regression classifier trained on postings in `nyc_jobs.csv`, labelled by a hand-written Job Category to path mapping (`src/model.py`; mapping TO CONFIRM). It falls back to text similarity when it recognizes no word or fails. Job scores do not use it.
5. If no skills are found for a job, show "Not enough information" instead of a score.

The score shows similarity. It is not the chance of being hired.

## 7. OpenAI use

- Explains a score when the student asks, and powers the chatbot.
- Explanations receive the score, matched and missing skills, and entries from `resources.csv`.
- The chatbot also receives public app content: paths, skill demand counts, open job listings,
  method, limitations and privacy text. It never receives the student's profile.
- Must not change scores or invent courses, links or eligibility.
- If the API fails, show a template explanation.
- Keep the key in Streamlit Secrets only. Never commit it to GitHub.
- Tell students not to enter personal details.

## 8. Project structure

```
SkillsBridge-for-CUNY/
├── app.py
├── pages/
│   ├── 1_Find_My_Path.py
│   ├── 2_In_Demand_Skills.py
│   ├── 3_Free_Resources.py
│   ├── 4_Job_Board.py
│   ├── (no 5: the chat is a pop-up in src/ui.py)
│   ├── 6_About_and_Ethics.py
│   ├── 7_Admin.py
│   ├── 8_Login.py
│   └── 9_Admin_Resources.py
├── src/
│   ├── data.py
│   ├── matching.py
│   └── ai.py
├── data/
├── notebooks/
├── requirements.txt
├── .gitignore
└── README.md
```

`requirements.txt`: streamlit, pandas, scikit-learn, openai, matplotlib

`.gitignore` must include `.streamlit/secrets.toml`.

## 9. Build tasks

- [ ] Get the job postings CSV
- [ ] Fix the notebook's duplicate merge and run it
- [ ] Create `skills.csv` and `paths.csv`
- [ ] Verify resources and fill `resources.csv`
- [ ] Build data loading and matching
- [ ] Build the pages from the UI mockups
- [ ] Add OpenAI explanation and chatbot
- [ ] Test matching by hand on a sample of jobs
- [ ] Deploy and test the public link

## 10. Submission checklist

Deadline: **Saturday 5 December, 4:30 PM EST (Sunday 2:30 AM Pakistan time)**

- [ ] Project Design Doc completed and signed off
- [ ] Public app link replaces the old network URL
- [ ] Public GitHub repository with README and Google Sites link
- [ ] `aiinnovationhub2026` added as collaborator
- [ ] Slides completed
- [ ] Video under 5 minutes on YouTube
- [ ] All items uploaded to the Challenge Website and shared as the guide requires

## 11. Judging fit (Data Science track)

| Criterion | Weight | How we address it |
|---|---|---|
| Impact and community relevance | 30% | Student examples and free resources |
| Ethics and equity | 20% | No student login, no stored profiles, clear limitations |
| Technical rigor | 20% | Cleaning, skill extraction, explainable scoring |
| Creativity and insight | 15% | Jobs, skills and resources in one journey |
| Use of NYC Open Data | 10% | Jobs NYC Postings |
| Presentation | 5% | Slides and video |

## 12. Limitations and risks

| Risk | Response |
|---|---|
| Government jobs are not the whole market | Label results clearly |
| Few postings target students | Say so, and allow other career levels |
| Keyword matching misses synonyms | Add synonyms to `skills.csv` |
| Eligibility differs by college | Show eligibility and verification date |
| Live data or API fails | Saved CSV and template explanation |

## 13. Next steps after submission

Accounts and saved jobs, alerts, more job sources, internship listings and monthly skill trends.

## 14. Open items

- Job postings CSV
- UI mockups
- Person with push access to the GitHub repository
