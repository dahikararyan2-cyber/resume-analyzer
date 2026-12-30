import io, re, json, sqlite3, hashlib
from datetime import datetime
from pathlib import Path

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

APP_DIR = Path(__file__).parent
DB_PATH = APP_DIR / "resume_history.db"

st.set_page_config(page_title="ResumeIQ | AI Resume Analyzer", page_icon="✦", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
:root { --ink:#172033; --muted:#718096; --accent:#6558d3; --line:#e8ebf2; }
.block-container {padding-top:2.0rem; padding-bottom:3rem; max-width:1450px;}
[data-testid="stSidebar"] {background:linear-gradient(180deg,#10182b 0%,#17233d 100%);}
[data-testid="stSidebar"] * {color:#eef2ff !important;}
/* Hide Streamlit's Deploy control and top-right overflow menu */
[data-testid="stAppDeployButton"], [data-testid="stToolbar"], [data-testid="stMainMenu"],
[data-testid="stHeaderActionElements"], button[title="View fullscreen"] {display:none !important;}
header[data-testid="stHeader"] {background:transparent; height:0.25rem;}
.hero {background:linear-gradient(120deg,#171d35,#342c70 65%,#6558d3);padding:34px 38px;border-radius:20px;color:white;margin-bottom:26px;box-shadow:0 12px 30px rgba(45,35,110,.16);}
.hero h1 {font-size:2.25rem;margin:0 0 9px 0;color:white;letter-spacing:-.03em;}
.hero p {color:#e0e3ff;margin:0;font-size:1.02rem;line-height:1.6;}
.metric-card {background:var(--secondary-background-color);border:1px solid var(--line);border-radius:16px;padding:19px 20px;min-height:120px;box-shadow:0 5px 18px rgba(20,30,60,.045);}
.metric-label {font-size:.82rem;color:var(--muted);font-weight:650;}
.metric-value {font-size:2rem;color:var(--text-color);font-weight:780;margin-top:5px;}
.metric-note {font-size:.78rem;color:var(--muted);}
.section-title {font-size:1.15rem;font-weight:700;color:var(--text-color);margin:10px 0 12px;}
.small-muted {color:var(--muted);font-size:.86rem;}
div.stButton > button[kind="primary"] {background:linear-gradient(100deg,#594bd0,#7667e8);border:0;border-radius:11px;min-height:2.8rem;font-weight:650;box-shadow:0 5px 14px rgba(101,88,211,.2);}
div.stDownloadButton > button {border-radius:10px;min-height:2.65rem;}
[data-testid="stFileUploader"], [data-testid="stTextArea"] textarea, [data-testid="stTextInput"] input {border-radius:12px;}
[data-testid="stSidebar"] .creator-card {margin-top:2rem;padding:16px 15px;border:1px solid rgba(226,232,255,.18);background:rgba(255,255,255,.055);border-radius:14px;}
.creator-kicker {font-size:.7rem;text-transform:uppercase;letter-spacing:.12em;color:#aeb9dc !important;font-weight:700;margin-bottom:7px;}
.creator-name {font-size:1rem;font-weight:750;color:#fff !important;margin-bottom:5px;}
.creator-meta {font-size:.78rem;color:#c3cce6 !important;line-height:1.5;}
.app-footer {text-align:center;color:#8992a8;font-size:.78rem;padding:12px 0 2px;}
</style>
""", unsafe_allow_html=True)

SKILL_BANK = {
    "Programming": ["python", "java", "c++", "c", "sql", "javascript", "typescript", "r"],
    "AI / Machine Learning": ["machine learning", "deep learning", "artificial intelligence", "nlp", "natural language processing", "computer vision", "tensorflow", "pytorch", "scikit-learn", "keras", "xgboost", "regression", "classification", "clustering", "neural networks", "generative ai", "llm", "prompt engineering"],
    "Data & Analytics": ["pandas", "numpy", "matplotlib", "seaborn", "plotly", "data analysis", "data visualization", "statistics", "eda", "excel", "power bi", "tableau"],
    "Development & Tools": ["streamlit", "flask", "django", "fastapi", "git", "github", "docker", "api", "rest api", "html", "css", "figma", "jupyter", "opencv", "linux"],
    "Cloud & Databases": ["aws", "azure", "google cloud", "gcp", "mysql", "postgresql", "sqlite", "mongodb", "cloud computing"]
}


def extract_text(upload):
    name = upload.name.lower()
    data = upload.getvalue()
    if name.endswith(".pdf"):
        import fitz
        doc = fitz.open(stream=data, filetype="pdf")
        return "\n".join(page.get_text("text") for page in doc)
    if name.endswith(".docx"):
        from docx import Document
        doc = Document(io.BytesIO(data))
        parts = [p.text for p in doc.paragraphs]
        for table in doc.tables:
            for row in table.rows:
                parts.append(" | ".join(c.text for c in row.cells))
        return "\n".join(parts)
    raise ValueError("Please upload a PDF or DOCX file.")


def clean(text):
    return re.sub(r"\s+", " ", text or "").strip()


def find_skills(text):
    low = clean(text).lower()
    found = {}
    for category, skills in SKILL_BANK.items():
        found[category] = sorted({s for s in skills if re.search(r"(?<![a-z0-9])" + re.escape(s) + r"(?![a-z0-9])", low)})
    return found


def extract_keywords(jd, resume, top_n=24):
    try:
        vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2), max_features=1800)
        matrix = vec.fit_transform([jd, resume])
        terms = vec.get_feature_names_out()
        weights = matrix[0].toarray()[0]
        ranked = sorted(zip(terms, weights), key=lambda x: x[1], reverse=True)
        resume_low = resume.lower()
        output = []
        for term, weight in ranked:
            if len(term) < 3 or term.isdigit():
                continue
            present = term.lower() in resume_low
            output.append({"Keyword": term, "Importance": round(float(weight), 3), "Status": "Matched" if present else "Missing"})
            if len(output) >= top_n: break
        return pd.DataFrame(output)
    except ValueError:
        return pd.DataFrame(columns=["Keyword", "Importance", "Status"])


def analyze(resume, jd):
    r, j = clean(resume), clean(jd)
    vec = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    try:
        sims = cosine_similarity(vec.fit_transform([r, j]))[0, 1]
    except ValueError:
        sims = 0.0
    rs, js = find_skills(r), find_skills(j)
    required = sorted({s for values in js.values() for s in values})
    present = sorted({s for values in rs.values() for s in values})
    matched = sorted(set(required) & set(present))
    missing = sorted(set(required) - set(present))
    skill_score = len(matched) / max(1, len(required))
    keywords = extract_keywords(j, r)
    kw_score = (keywords.Status == "Matched").mean() if not keywords.empty else 0
    # Transparent heuristic: similarity 40%, skill coverage 40%, keyword coverage 20%.
    score = round(100 * (0.40 * sims + 0.40 * skill_score + 0.20 * kw_score))
    categories = []
    for category in SKILL_BANK:
        req = set(js[category]); have = set(rs[category]);
        categories.append({"Category": category, "Required": len(req), "Matched": len(req & have), "Coverage": round(100 * len(req & have) / max(1, len(req))) if req else 0})
    return {"score": score, "similarity": sims, "skill_score": skill_score, "keyword_score": kw_score,
            "resume_skills": rs, "jd_skills": js, "matched": matched, "missing": missing,
            "keywords": keywords, "categories": pd.DataFrame(categories)}


def save_history(filename, score, jd_title):
    con = sqlite3.connect(DB_PATH)
    con.execute("CREATE TABLE IF NOT EXISTS analyses (id INTEGER PRIMARY KEY, created TEXT, filename TEXT, jd_title TEXT, score INTEGER)")
    con.execute("INSERT INTO analyses(created,filename,jd_title,score) VALUES(?,?,?,?)", (datetime.now().isoformat(timespec="seconds"), filename, jd_title[:100], int(score)))
    con.commit(); con.close()


def make_pdf_report(result, filename, role):
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import mm
    buf = io.BytesIO(); doc = SimpleDocTemplate(buf, pagesize=A4, rightMargin=18*mm, leftMargin=18*mm, topMargin=16*mm, bottomMargin=16*mm)
    styles = getSampleStyleSheet(); story = []
    story += [Paragraph("ResumeIQ — Job Match Report", styles["Title"]), Paragraph(f"Resume: {filename} | Role: {role or 'Not specified'}", styles["Normal"]), Spacer(1, 8*mm)]
    story += [Paragraph(f"<b>Job Match Score: {result['score']} / 100</b>", styles["Heading2"]), Paragraph("This is a heuristic estimate, not a score from a specific ATS vendor.", styles["Italic"]), Spacer(1, 4*mm)]
    story += [Paragraph("Score breakdown", styles["Heading2"])]
    data = [["Component", "Result"], ["Text similarity", f"{result['similarity']*100:.1f}%"], ["Required skill coverage", f"{result['skill_score']*100:.1f}%"], ["Keyword coverage", f"{result['keyword_score']*100:.1f}%"]]
    t = Table(data, colWidths=[90*mm, 60*mm]); t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor('#29245c')), ("TEXTCOLOR",(0,0),(-1,0),colors.white), ("GRID",(0,0),(-1,-1),.4,colors.HexColor('#dddddd')), ("PADDING",(0,0),(-1,-1),7)])); story += [t, Spacer(1,5*mm)]
    story += [Paragraph("Matched skills", styles["Heading2"]), Paragraph(", ".join(result['matched']) or "No matched skills detected.", styles["BodyText"]), Spacer(1,3*mm)]
    story += [Paragraph("Skills to address", styles["Heading2"]), Paragraph(", ".join(result['missing']) or "No missing skills detected from the built-in skill list.", styles["BodyText"]), Spacer(1,4*mm)]
    story += [Paragraph("Keyword review", styles["Heading2"])]
    kd = [["Keyword", "Importance", "Status"]] + [[str(x.Keyword), str(x.Importance), str(x.Status)] for x in result['keywords'].itertuples(index=False)]
    kt = Table(kd, colWidths=[75*mm,35*mm,40*mm], repeatRows=1); kt.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),colors.HexColor('#29245c')), ("TEXTCOLOR",(0,0),(-1,0),colors.white), ("GRID",(0,0),(-1,-1),.3,colors.lightgrey), ("PADDING",(0,0),(-1,-1),5)])); story += [kt]
    doc.build(story); return buf.getvalue()


def make_docx_suggestions(resume_text, result):
    from docx import Document
    from docx.shared import Pt, RGBColor
    doc = Document(); doc.add_heading("Resume Improvement Worksheet", 0)
    doc.add_paragraph("Use this worksheet to tailor your resume. Verify every suggested change and never add skills or experience you do not actually have.")
    doc.add_heading("Target role analysis", level=1)
    doc.add_paragraph(f"Job Match Score: {result['score']}/100 (heuristic estimate)")
    doc.add_heading("Skills already detected", level=1); doc.add_paragraph(", ".join(result['matched']) or "No matching skills detected.")
    doc.add_heading("Skills mentioned in the job description but not detected", level=1); doc.add_paragraph(", ".join(result['missing']) or "None detected from the built-in skill library.")
    doc.add_heading("Suggested next steps", level=1)
    for item in ["Add relevant missing terms only where they truthfully describe your knowledge or experience.", "Move the most relevant projects and technical skills closer to the top.", "Rewrite project bullets using action + method/tool + measurable outcome; do not invent metrics.", "Use standard headings such as Education, Skills, Experience and Projects.", "Proofread dates, spelling, contact details and document formatting."]:
        doc.add_paragraph(item, style="List Bullet")
    doc.add_heading("Original resume text (reference)", level=1)
    for line in resume_text.splitlines():
        if line.strip(): doc.add_paragraph(line.strip())
    buf=io.BytesIO(); doc.save(buf); return buf.getvalue()

# Sidebar
with st.sidebar:
    st.markdown("## ✦ ResumeIQ")
    st.caption("Resume intelligence workspace")
    page = st.radio("Workspace", ["Analyzer", "How it works", "Analysis history"], label_visibility="collapsed")
    st.divider()
    st.markdown("""
    <div class="creator-card">
      <div class="creator-kicker">Designed & developed by</div>
      <div class="creator-name">Aryan Rajesh Dahikar</div>
      <div class="creator-meta">Project created: 21/04/2026<br/>Resume intelligence · AI/ML project</div>
    </div>
    """, unsafe_allow_html=True)

if page == "Analyzer":
    st.markdown('<div class="hero"><h1>Make every application count.</h1><p>Understand how your resume aligns with a role — then improve it with evidence-based suggestions.</p></div>', unsafe_allow_html=True)
    left, right = st.columns([1,1], gap="large")
    with left:
        st.markdown("### 01 · Your resume")
        upload = st.file_uploader("Upload your resume", type=["pdf", "docx"], help="PDF or Microsoft Word (.docx), maximum 10 MB recommended.")
        if upload: st.success(f"Ready to analyze: {upload.name}")
    with right:
        st.markdown("### 02 · Target job")
        role = st.text_input("Job title (optional)", placeholder="e.g. Junior Machine Learning Engineer")
        jd = st.text_area("Paste the job description", height=180, placeholder="Paste the complete job description here...")
    analyze_btn = st.button("✦ Analyze resume", type="primary", width="stretch", disabled=not (upload and jd.strip()))
    if analyze_btn:
        try:
            resume_text = extract_text(upload)
            if len(clean(resume_text)) < 40: st.error("Not enough readable text was found. Try a text-based PDF or DOCX file."); st.stop()
            result = analyze(resume_text, jd)
            st.session_state["analysis_result"] = result
            st.session_state["resume_text"] = resume_text
            st.session_state["resume_filename"] = upload.name
            st.session_state["role"] = role
            save_history(upload.name, result["score"], role or "Unspecified")
        except Exception as e:
            st.error(f"Could not analyze this file: {e}")
    if "analysis_result" in st.session_state:
        result=st.session_state["analysis_result"]; resume_text=st.session_state["resume_text"]
        st.divider(); st.markdown("## Your analysis")
        m1,m2,m3,m4=st.columns(4)
        vals=[("Job Match Score",f"{result['score']}%","Overall estimated alignment"),("Skills matched",str(len(result['matched'])),"Detected in both documents"),("Skills to address",str(len(result['missing'])),"Present in job description"),("Text similarity",f"{result['similarity']*100:.1f}%","TF-IDF cosine similarity")]
        for col,(label,value,note) in zip([m1,m2,m3,m4],vals):
            with col: st.markdown(f'<div class="metric-card"><div class="metric-label">{label}</div><div class="metric-value">{value}</div><div class="metric-note">{note}</div></div>',unsafe_allow_html=True)
        st.caption("Scoring method: 40% TF-IDF text similarity + 40% detected skill coverage + 20% important keyword coverage. This is an explainable estimate, not a guarantee of ATS performance or interview selection.")
        c1,c2=st.columns([1,1],gap="large")
        with c1:
            st.markdown("### Match overview")
            gauge=go.Figure(go.Indicator(mode="gauge+number",value=result['score'],number={'suffix':'%'},gauge={'axis':{'range':[0,100]},'bar':{'color':'#6558d3'},'steps':[{'range':[0,40],'color':'#fce8e6'},{'range':[40,70],'color':'#fff2cc'},{'range':[70,100],'color':'#dff3e8'}]}))
            gauge.update_layout(height=260,margin=dict(l=20,r=20,t=25,b=10),paper_bgcolor='rgba(0,0,0,0)'); st.plotly_chart(gauge,width="stretch")
        with c2:
            st.markdown("### Skill coverage by category")
            cat=result['categories']; fig=px.bar(cat,x="Category",y="Coverage",text="Coverage",range_y=[0,100])
            fig.update_traces(marker_color="#6558d3",texttemplate="%{text}%",textposition="outside"); fig.update_layout(height=260,margin=dict(l=10,r=10,t=15,b=5),yaxis_title="Coverage (%)",xaxis_title="",showlegend=False); st.plotly_chart(fig,width="stretch")
        st.markdown("### Skill gap analysis")
        a,b=st.columns(2)
        with a:
            st.markdown("**Detected matching skills**")
            if result['matched']: st.success(" · ".join(result['matched']))
            else: st.info("No matching skills detected from the built-in skill library.")
        with b:
            st.markdown("**Job skills not detected in your resume**")
            if result['missing']: st.warning(" · ".join(result['missing']))
            else: st.success("No gaps detected in the built-in skill library.")
        st.markdown("### Important keyword review")
        kw=result['keywords']
        if not kw.empty:
            fig=px.bar(kw.sort_values("Importance",ascending=True),x="Importance",y="Keyword",color="Status",orientation="h",color_discrete_map={"Matched":"#20a779","Missing":"#e49a35"})
            fig.update_layout(height=max(320, len(kw)*24),margin=dict(l=10,r=10,t=10,b=10),xaxis_title="Relative TF-IDF importance",yaxis_title="",legend_title="Resume status"); st.plotly_chart(fig,width="stretch")
            st.dataframe(kw, width="stretch", hide_index=True)
        st.markdown("### Action plan")
        actions=[]
        if result['missing']: actions.append("Review the missing skills above. Add only those you genuinely know, and consider learning the others.")
        actions += ["Prioritize the most relevant project and internship bullets for this role.","Use job-description terminology naturally where it accurately describes your work.","For each project, state the problem, your contribution, tools used and a verifiable result.","Keep formatting simple: one column, standard section headings and selectable text."]
        for i,action in enumerate(actions,1): st.markdown(f"**{i}.** {action}")
        st.markdown("### Export your results")
        x,y=st.columns(2)
        with x: st.download_button("⬇ Download analysis report (PDF)",data=make_pdf_report(result,st.session_state['resume_filename'],st.session_state['role']),file_name="ResumeIQ_Analysis_Report.pdf",mime="application/pdf",width="stretch")
        with y: st.download_button("⬇ Download improvement worksheet (DOCX)",data=make_docx_suggestions(resume_text,result),file_name="ResumeIQ_Improvement_Worksheet.docx",mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",width="stretch")
        st.info("The worksheet is a guided improvement document, not an automatically rewritten resume. It preserves your source text and avoids inventing qualifications or achievements.")
elif page == "How it works":
    st.markdown("## How ResumeIQ works")
    st.markdown("1. **Extract:** Reads selectable text from PDF or DOCX resumes.\n2. **Compare:** Uses TF-IDF and cosine similarity to estimate document relevance.\n3. **Detect:** Checks for skills from a transparent built-in skill library.\n4. **Prioritize:** Extracts important job-description terms and marks which appear in the resume.\n5. **Visualize:** Presents score breakdowns, category coverage and keyword gaps.\n6. **Export:** Creates a PDF analysis report and DOCX improvement worksheet.")
    st.warning("Limitations: skill detection is dictionary-based; synonyms and context may be missed. Image-only/scanned PDFs need OCR, which is not included. No ATS vendor score is claimed. Review every suggestion before applying.")
    st.markdown("### Suggested workflow")
    st.markdown("Tailor one truthful version of your resume for each role. Do not add a keyword, skill, certification, date or metric unless it is accurate.")
else:
    st.markdown("## Analysis history")
    if DB_PATH.exists():
        con=sqlite3.connect(DB_PATH); hist=pd.read_sql_query("SELECT created AS Date, filename AS Resume, jd_title AS Role, score AS Score FROM analyses ORDER BY id DESC LIMIT 100",con); con.close()
        if not hist.empty:
            st.dataframe(hist,width="stretch",hide_index=True)
            st.plotly_chart(px.line(hist.sort_values("Date"),x="Date",y="Score",markers=True,title="Recent match-score trend"),width="stretch")
        else: st.info("No analyses yet. Run your first analysis to start tracking progress.")
    else: st.info("No analyses yet. Run your first analysis to start tracking progress.")
    st.caption("History is stored locally in resume_history.db. Delete that file to clear the history.")

st.divider()
st.markdown('<div class="app-footer">✦ ResumeIQ · Created by Aryan Rajesh Dahikar · 21/04/2026 · Match scores are estimates and do not guarantee ATS ranking or hiring outcomes.</div>', unsafe_allow_html=True)
