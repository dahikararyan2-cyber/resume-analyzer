# ✦ ResumeIQ – AI Resume Analyzer & Job Match Optimizer

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Framework-Streamlit-FF4B4B)
![Machine Learning](https://img.shields.io/badge/AI-Machine%20Learning-purple)
![Status](https://img.shields.io/badge/Project-Active-success)
![License](https://img.shields.io/badge/License-MIT-green)

**ResumeIQ** is a Python-based resume analysis application designed to help job seekers understand how well their resumes match a particular job description.

Users can upload their resumes, paste a job description, analyze relevant skills and keywords, view graphical analytics and receive practical recommendations to improve their resumes.

The application provides an estimated job match score using Natural Language Processing (NLP), TF-IDF vectorization, cosine similarity and a predefined technical skill library.

---

## 📌 Table of Contents

1. Project Overview
2. Key Features
3. Technology Stack
4. Project Structure
5. System Requirements
6. Installation Guide
7. How to Run the Application
8. How to Use ResumeIQ
9. Understanding the Analysis
10. Troubleshooting and Error Solutions
11. Limitations
12. Privacy and Data Handling
13. Future Improvements
14. Disclaimer
15. Developer Information

---

## 1. Project Overview

ResumeIQ aims to simplify the process of tailoring a resume to a specific job opportunity.

Traditional resume checking can be time-consuming. ResumeIQ helps users identify relevant skills, missing keywords and areas that need improvement through an easy-to-use graphical interface.

### How it works

1. Upload a resume in PDF or DOCX format.
2. Paste the target job description.
3. Extract readable text from the uploaded resume.
4. Analyze the resume and job description.
5. Calculate an estimated job match score.
6. Identify matched and missing technical skills.
7. Display interactive graphical analytics.
8. Generate an analysis report and improvement worksheet.

---

## 2. Key Features

### Resume Analysis
- Upload PDF and DOCX resumes.
- Extract text from uploaded documents.
- Analyze resume content against a job description.

### Job Match Analysis
- Calculate an estimated job match score.
- Compare resume content with job requirements.
- Identify relevant and missing technical skills.
- Analyze important keywords.

### Graphical Analytics
- Interactive job match score gauge.
- Skill coverage by category.
- Keyword importance visualization.
- Matched versus missing skill analysis.

### Resume Improvement
- Identify missing technical keywords.
- Highlight skills that need attention.
- Provide recommendations for improving resume content.
- Suggest ways to make project descriptions more relevant.

### Export Options
- Download a PDF analysis report.
- Download a DOCX resume improvement worksheet.

### Analysis History
- Store previous analysis records locally.
- View previous resume scores.
- Track match-score trends over time.

---

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| Pandas | Data processing |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning and NLP |
| TF-IDF | Keyword vectorization |
| Cosine Similarity | Text similarity calculation |
| Plotly | Interactive visualizations |
| PyMuPDF | PDF text extraction |
| python-docx | DOCX document processing |
| SQLite | Local analysis history |
| ReportLab | PDF report generation |

---

## 4. Project Structure

```text
ai_resume_analyzer/
│
├── app.py
│
├── requirements.txt
│
├── README.md
│
├── Run_ResumeIQ_Windows.bat
│
├── resume_history.db
│
└── tests/
    └── test_analysis.py
```

**Important files:**

- `app.py` – Main application and analysis logic.
- `requirements.txt` – Required Python libraries.
- `README.md` – Project documentation.
- `Run_ResumeIQ_Windows.bat` – Windows startup script.
- `resume_history.db` – Local analysis history database.
- `tests/` – Project testing files.

The database file may be created automatically when analysis history is first saved.

---

## 5. System Requirements

Before installing ResumeIQ, make sure your computer has:

| Requirement | Recommended |
|---|---|
| Operating System | Windows 10 / 11 |
| Python | 3.10 or newer |
| RAM | 8 GB recommended |
| Storage | 500 MB free space or more |
| Code Editor | Visual Studio Code |
| Browser | Chrome, Edge or Firefox |
| Internet | Required for initial package installation |

Python and pip must be accessible from the terminal.

Check your installation:

```powershell
python --version
python -m pip --version
```

If the Python command is unavailable, install Python from:

https://www.python.org/downloads/

During installation, enable **Add Python to PATH**.

---

## 6. Installation Guide

### Step 1: Download the project

Download or clone the project repository.

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Alternatively, download the ZIP and extract it.

### Step 2: Open the project

Open Visual Studio Code.

Select:

File → Open Folder → ai_resume_analyzer

### Step 3: Open the terminal

Use:

```text
Ctrl + `
```

Make sure the terminal is opened inside the project directory.

### Step 4: Create a virtual environment

```powershell
python -m venv .venv
```

A virtual environment keeps project dependencies separate from other Python projects.

### Step 5: Activate the virtual environment

For Windows PowerShell:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then:

```powershell
.\.venv\Scripts\Activate.ps1
```

If successful, your terminal should display:

```text
(.venv) PS C:\...\ai_resume_analyzer>
```

### Step 6: Install required libraries

```powershell
python -m pip install --upgrade pip
```

Then:

```powershell
python -m pip install -r requirements.txt
```

### Step 7: Start the application

```powershell
python -m streamlit run app.py
```

Open the local application:

http://localhost:8501

---

## 7. Alternative Installation Without Activating the Virtual Environment

If Windows blocks PowerShell scripts, you can run the virtual environment's Python directly.

You do not need to activate it.

Install dependencies:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
```

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Start ResumeIQ:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

This method avoids the PowerShell activation restriction.

---

## 8. How to Use ResumeIQ – Beginner's Guide

### Step 1: Open the application

Start ResumeIQ using the terminal command.

Wait for the application to open in your browser.

### Step 2: Upload your resume

Go to the resume upload section.

Select your resume from your computer.

Supported formats:

- PDF
- DOCX

Use a text-based PDF rather than a scanned image.

### Step 3: Enter the job title

Enter the position you want to apply for.

Example:

Junior AI/ML Engineer

### Step 4: Paste the job description

Copy the complete job description from the company's internship or job listing.

Paste it into the Job Description field.

Include the responsibilities and required skills whenever possible.

### Step 5: Analyze your resume

Click:

**Analyze Resume**

Wait for the application to process your documents.

### Step 6: Understand the results

Review:

- Overall job match score.
- Number of matched skills.
- Missing skills.
- Text similarity.
- Skill coverage charts.
- Important keyword review.
- Recommended improvement actions.

### Step 7: Export your results

Use the available download options:

1. Download Analysis Report (PDF).
2. Download Improvement Worksheet (DOCX).

Review the recommendations before making changes to your actual resume.

---

## 9. Understanding the Job Match Score

ResumeIQ uses a transparent heuristic scoring approach.

The current score consists of three components:

| Component | Weight |
|---|---:|
| TF-IDF Text Similarity | 40% |
| Required Skill Coverage | 40% |
| Important Keyword Coverage | 20% |
| Total | 100% |

### Scoring Formula

```text
Job Match Score =

(Text Similarity × 0.40)

+ (Skill Coverage × 0.40)

+ (Keyword Coverage × 0.20)
```

The final score is multiplied by 100 and rounded to the nearest whole number.

### Example

Suppose the analysis produces:

- Text similarity: 70%
- Skill coverage: 60%
- Keyword coverage: 80%

Then:

```text
(70 × 0.40) + (60 × 0.40) + (80 × 0.20)

= 28 + 24 + 16

= 68%
```

The estimated Job Match Score is **68%**.

**Important:** This score is an estimate generated by the application's own algorithm. It is not an official ATS score.

---

## 10. Troubleshooting and Error Solutions

Here are common errors you might encounter while installing or running ResumeIQ.

### Error 1: PowerShell Scripts Are Disabled

**Error message:**

```text
Activate.ps1 cannot be loaded because
running scripts is disabled on this system.
```

**Solution:**

Run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Then:

```powershell
.\.venv\Scripts\Activate.ps1
```

Alternatively, skip activation and run:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

The execution policy change applies only to the current PowerShell session.

### Error 2: No Module Named fitz

**Error message:**

```text
ModuleNotFoundError: No module named 'fitz'
```

**Solution:**

```powershell
python -m pip install --upgrade PyMuPDF
```

Verify:

```powershell
python -c "import fitz; print('PyMuPDF working')"
```

### Error 3: No Module Named reportlab

**Error message:**

```text
ModuleNotFoundError: No module named 'reportlab'
```

**Solution:**

```powershell
python -m pip install reportlab
```

### Error 4: No Module Named streamlit

**Error message:**

```text
ModuleNotFoundError: No module named 'streamlit'
```

**Solution:**

```powershell
python -m pip install streamlit
```

### Error 5: No Module Named docx

**Error message:**

```text
ModuleNotFoundError: No module named 'docx'
```

**Solution:**

```powershell
python -m pip install python-docx
```

Remember that the installation package is `python-docx`, while the Python import is `docx`.

### Error 6: No Module Named sklearn

**Error message:**

```text
ModuleNotFoundError: No module named 'sklearn'
```

**Solution:**

```powershell
python -m pip install scikit-learn
```

### Error 7: Streamlit Command Not Found

**Error message:**

```text
streamlit is not recognized as an internal or external command.
```

**Solution:**

Use:

```powershell
python -m streamlit run app.py
```

### Error 8: Address Already in Use

**Error message:**

```text
Port 8501 is already in use.
```

**Solution:**

Run the application on another port:

```powershell
python -m streamlit run app.py --server.port 8502
```

### Error 9: PDF Has No Readable Text

**Possible cause:**

Your PDF may contain scanned images instead of selectable text.

**Solution:**

- Use a text-based PDF.
- Export your resume directly from Microsoft Word.
- Alternatively, use a DOCX file.

OCR support is not currently included.

### Error 10: Requirements Installation Fails

Run:

```powershell
python -m pip install --upgrade pip setuptools wheel
```

Then:

```powershell
python -m pip install -r requirements.txt
```

If a particular package fails, check your Python version and the package's compatibility.

### Error 11: Deprecated use_container_width Warning

**Old code:**

```python
st.plotly_chart(fig, use_container_width=True)
```

**Updated code:**

```python
st.plotly_chart(fig, width="stretch")
```

For content-sized components, use:

```python
width="content"
```

Search the project for `use_container_width` and replace all remaining occurrences where supported by the relevant Streamlit component.

### Error 12: Application Opens but Shows a Blank Page

Try:

```powershell
python -m pip install --upgrade streamlit
```

Then restart:

```powershell
python -m streamlit run app.py
```

Also check the terminal for the actual Python traceback.

---

## 11. Limitations

ResumeIQ is an educational AI/ML project and currently has the following limitations:

1. Skill detection uses a predefined technical skill dictionary.
2. Different words with similar meanings may not always be recognized.
3. Scanned PDFs and image-based resumes are not supported through OCR.
4. The job match score is an estimated score, not an official ATS evaluation.
5. Resume formatting and visual layout are not comprehensively evaluated.
6. Automatic LLM-based resume rewriting is not currently included.
7. The improvement worksheet provides recommendations rather than generating a fully redesigned resume.
8. Analysis history stores basic information locally.
9. The application does not guarantee job selection or interview opportunities.
10. Results depend on the quality and completeness of the uploaded resume and job description.

---

## 12. Privacy and Data Handling

ResumeIQ is designed for local use.

- Resume files are processed by the local application.
- The analysis history database stores the filename, role and score.
- The application does not need an external AI API for its current core analysis.
- Uploaded resume text is not intentionally saved in the analysis history database.

**Security recommendation:** Do not upload confidential documents to an untrusted deployment. Protect your local computer and avoid committing personal resumes, databases or confidential files to GitHub.

---

## 13. Future Improvements

The following features can make ResumeIQ more advanced:

| Planned Feature | Description |
|---|---|
| AI Resume Rewriting | Generate improved resume content using an LLM |
| ATS Formatting Checker | Identify structural and formatting problems |
| OCR Integration | Extract text from scanned resumes |
| Resume Templates | Create professional resume layouts |
| Before & After Comparison | Compare original and improved resumes |
| Advanced NLP | Improve contextual skill recognition |
| Semantic Matching | Recognize related skills and phrases |
| Job Recommendation | Recommend relevant job opportunities |
| Resume Version Management | Save multiple tailored resume versions |
| Interview Preparation | Generate role-specific interview questions |

These are proposed enhancements and are not all implemented in the current version.

---

## 14. Disclaimer

ResumeIQ is developed for educational, research and portfolio demonstration purposes.

The Job Match Score is a heuristic estimate and should not be interpreted as an official ATS score.

Users are responsible for verifying all suggested resume improvements. Never include skills, qualifications, certifications, work experience or achievements that you do not genuinely possess.

---

## 15. Developer Information

**Project Name:** ResumeIQ – AI Resume Analyzer & Job Match Optimizer

**Developed by:** Aryan Rajesh Dahikar

**Created Date:** 21 April 2026

**Location:** Pune, Maharashtra, India

**Project Domain:** Artificial Intelligence and Machine Learning

**Primary Language:** Python

**Framework:** Streamlit

**Project Category:** AI / ML / NLP / Data Analytics

### Developer Skills Applied

- Python Programming
- Machine Learning
- Natural Language Processing
- Data Processing
- Data Visualization
- Streamlit Application Development
- Text Similarity Analysis
- Software Testing

---

### Thank You for Using ResumeIQ!

If you find this project useful, consider giving it a star on GitHub.

**ResumeIQ – Make Every Application Count.** ✦
