from typing import Dict, Set, Optional

WEIGHT_SKILLS = 0.5
WEIGHT_EDUCATION = 0.3
WEIGHT_EXPERIENCE = 0.2

_DEGREE_RANK = {
    None: 0,
    'diploma': 1,
    'bachelor': 2,
    'master': 3,
    'phd': 4,
}


def _score_education(resume_degree: Optional[str], required_degree: Optional[str]) -> float:
    if required_degree is None:
        return 100.0 if resume_degree is not None else 0.0
    return 100.0 if _DEGREE_RANK.get(resume_degree, 0) >= _DEGREE_RANK.get(required_degree, 0) else 0.0


def _score_experience(resume_years: int, required_years: int) -> float:
    if required_years <= 0:
        return 100.0 if resume_years >= 0 else 0.0
    ratio = min(1.0, resume_years / max(1, required_years))
    return round(ratio * 100.0, 2)


def compute_scores(resume_skills: Set[str], jd_keywords: Set[str], *, resume_degree: Optional[str] = None, resume_years: int = 0, required_degree: Optional[str] = None, required_years: int = 0) -> Dict:
    matched = resume_skills & jd_keywords
    missing = jd_keywords - resume_skills

    skills_score = (len(matched) / len(jd_keywords)) * 100 if jd_keywords else 0.0

    education_score = _score_education(resume_degree, required_degree)
    experience_score = _score_experience(resume_years, required_years)

    overall = (
        skills_score * WEIGHT_SKILLS
        + education_score * WEIGHT_EDUCATION
        + experience_score * WEIGHT_EXPERIENCE
    )

    return {
        'matched_skills': sorted(list(matched)),
        'missing_skills': sorted(list(missing)),
        'skills_score': round(skills_score, 2),
        'education_score': round(education_score, 2),
        'experience_score': round(experience_score, 2),
        'overall_score': round(overall, 2),
    }

