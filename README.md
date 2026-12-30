# ResumeIQ — AI Resume Analyzer & Job Match Optimizer

A portfolio-ready Streamlit application that compares a PDF/DOCX resume with a job description and presents an explainable job-match estimate, detected skill gaps, important keyword coverage, charts, and downloadable reports.

## Features
- PDF and DOCX resume text extraction
- Job description input and optional target-role label
- Transparent heuristic score: 40% TF-IDF similarity + 40% detected skill coverage + 20% keyword coverage
- Skill matching and missing-skill review across five categories
- Interactive Plotly gauge and category/keyword charts
- PDF analysis report and DOCX improvement worksheet
- Local SQLite history (stores filename, role, score and timestamp only)
- No paid API key required

## Requirements
- Python 3.10 or newer
- Internet access for the first-time pip installation only

## Windows installation (PowerShell)
```powershell
cd path\to\ai_resume_analyzer
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```
If PowerShell blocks activation, run this once in the same terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## macOS / Linux
```bash
cd ai_resume_analyzer
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

Streamlit opens the application in your browser, usually at `http://localhost:8501`.

## How to use
1. Open **Analyzer**.
2. Upload a selectable-text PDF or DOCX resume.
3. Paste the complete target job description.
4. Optionally enter the role title.
5. Select **Analyze resume**.
6. Review the score, category coverage, matching/missing skills and keyword chart.
7. Download the PDF report or DOCX improvement worksheet.

## Project structure
```text
ai_resume_analyzer/
├── app.py
├── requirements.txt
├── README.md
├── sample_job_description.txt
├── .gitignore
└── tests/
    └── test_analysis.py
```

## Scoring methodology
The score is a heuristic estimate, not an actual score from a specific ATS provider:
- 40% TF-IDF cosine similarity between resume and job description
- 40% coverage of skills detected in both documents using the built-in skill dictionary
- 20% coverage of high-weight job-description terms

The skill dictionary is intentionally visible in `app.py` and can be expanded for a target industry. The score should be treated as a comparison aid, not a hiring prediction.

## Limitations and responsible use
- Scanned/image-only PDFs are not OCR-processed. Use a text-based PDF or DOCX.
- Skill detection is dictionary-based and can miss synonyms, abbreviations and context.
- A keyword appearing in a resume does not prove proficiency.
- The app does not invent achievements, qualifications, skills or metrics. Users must verify all edits.
- Do not upload confidential or third-party personal data without permission.
- Analysis is local to the machine running Streamlit. The SQLite history file is stored beside the app.

## Next development opportunities
- Add OCR for scanned resumes.
- Add a curated synonym/skill taxonomy and contextual NLP extraction.
- Add optional LLM integration for grounded bullet rewrites, with user review.
- Add user accounts and secure deployment only after implementing authentication, encryption and data-retention controls.


## App branding
The sidebar credits the project to Aryan Rajesh Dahikar and displays the requested project date, 21/04/2026. Streamlit's Deploy button and overflow menu are hidden in the app interface using CSS. These controls are part of Streamlit's hosting interface and may be rendered differently across Streamlit versions.
