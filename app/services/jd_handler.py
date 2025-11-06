from typing import Set, Dict, Optional
import re
from app.services.nlp_engine import extract_skills


def extract_keywords_from_text(text: str) -> Set[str]:
    # Use the same skill extractor as the resume to avoid counting generic words
    return extract_skills(text)


def parse_jd_requirements(text: str) -> Dict:
    t = text.lower()

    # Years of experience: patterns like "3+ years", "2 years", "5 yrs"
    years_matches = re.findall(r"(\d+)(?:\s*\+)?\s*(?:years|yrs)", t)
    required_years: int = 0
    if years_matches:
        required_years = max(int(y) for y in years_matches)

    # Degree requirements: phd > master > bachelor > diploma
    degree_map = {
        'phd': ['phd', 'ph.d', 'doctorate'],
        'master': ["master's", 'masters', 'm.sc', 'msc', 'mtech', 'm.tech', 'mca'],
        'bachelor': ["bachelor's", 'bachelors', 'b.sc', 'bsc', 'btech', 'b.tech', 'be', 'b.e'],
        'diploma': ['diploma']
    }

    required_degree: Optional[str] = None
    for level in ['phd', 'master', 'bachelor', 'diploma']:
        if any(k in t for k in degree_map[level]):
            required_degree = level
            break

    return {
        'required_years': required_years,
        'required_degree': required_degree,
    }

