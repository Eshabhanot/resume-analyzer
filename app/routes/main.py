import os
import json
import uuid
from flask import Blueprint, render_template, request, redirect, url_for, current_app, flash
from werkzeug.utils import secure_filename
from app.services.parser import extract_text_from_file
from app.services.jd_handler import extract_keywords_from_text, parse_jd_requirements
from app.services.nlp_engine import extract_skills, extract_degree, extract_years_experience
from app.services.scoring import compute_scores
from app.services.recommender import generate_recommendations

ALLOWED_EXTENSIONS = {'.pdf', '.docx', '.doc'}

main_bp = Blueprint('main', __name__)


def allowed_file(filename: str) -> bool:
    _, ext = os.path.splitext(filename.lower())
    return ext in ALLOWED_EXTENSIONS


@main_bp.route('/', methods=['GET'])
def index():
    return render_template('index.html')


@main_bp.route('/analyze', methods=['POST'])
def analyze():
    upload_folder = current_app.config['UPLOAD_FOLDER']
    os.makedirs(upload_folder, exist_ok=True)

    resume_file = request.files.get('resume')
    jd_text = request.form.get('jd_text', '').strip()

    if not resume_file or resume_file.filename == '':
        flash('Please upload a resume file (PDF/DOC/DOCX).')
        return redirect(url_for('main.index'))

    if not allowed_file(resume_file.filename):
        flash('Unsupported file format. Please upload PDF, DOC, or DOCX.')
        return redirect(url_for('main.index'))

    if not jd_text:
        flash('Please paste a job description.')
        return redirect(url_for('main.index'))

    safe_name = secure_filename(resume_file.filename)
    unique_name = f"{uuid.uuid4().hex}_{safe_name}"
    file_path = os.path.join(upload_folder, unique_name)
    resume_file.save(file_path)

    try:
        resume_text = extract_text_from_file(file_path)
        jd_keywords = extract_keywords_from_text(jd_text)
        jd_req = parse_jd_requirements(jd_text)

        resume_skills = extract_skills(resume_text)
        resume_degree = extract_degree(resume_text)
        resume_years = extract_years_experience(resume_text)

        results = compute_scores(
            resume_skills,
            jd_keywords,
            resume_degree=resume_degree,
            resume_years=resume_years,
            required_degree=jd_req.get('required_degree'),
            required_years=jd_req.get('required_years', 0),
        )
        recommendations = generate_recommendations(results)

        try:
            os.remove(file_path)
        except OSError:
            pass

        return render_template(
            'result.html',
            resume_skills=sorted(list(resume_skills)),
            jd_keywords=sorted(list(jd_keywords)),
            results=results,
            recommendations=recommendations,
        )

    except Exception as exc:
        try:
            os.remove(file_path)
        except OSError:
            pass
        flash(f'Failed to analyze the resume: {exc}')
        return redirect(url_for('main.index'))

