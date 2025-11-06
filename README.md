# Resume Analyzer

A lightweight web app that analyzes a resume against a job description and produces a skills match score, matched/missing skills, and recommendations. Files are processed and deleted after analysis; no persistent storage.

## Features
- Upload resume: PDF/DOC/DOCX
- Paste job description text
- Extract skills using a lexicon-based NLP pass
- Compute match score (skills) and show recommendations

## Quickstart

### 1) Create and activate venv (Windows PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies
```powershell
pip install -r requirements.txt
```

### 3) Run the app
```powershell
python app.py
```
Visit http://localhost:5000 in your browser.

## Project Structure
```
app.py
app/
  routes/main.py
  services/
    parser.py
    jd_handler.py
    nlp_engine.py
    scoring.py
    recommender.py
  templates/
    base.html
    index.html
    result.html
  static/css/styles.css
skills_lexicon.json
```

## Notes
- Max file size: 5 MB
- English-only processing
- Skill extraction uses a simple lexicon; expand `skills_lexicon.json` for better coverage
- Education/experience scoring are placeholders; can be enhanced with rule-based or ML extraction

## Future Improvements
- Use spaCy models for NER and phrase matching
- Add TF-IDF/cosine similarity for semantic JD-resume matching
- Expand recommendations with course links and targeted tips
- Add API endpoints (JSON) and ATS integrations

