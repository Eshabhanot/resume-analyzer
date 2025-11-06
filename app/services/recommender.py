from typing import Dict, List


def generate_recommendations(results: Dict) -> List[str]:
    recos = []
    missing = results.get('missing_skills', [])
    skills_score = results.get('skills_score', 0.0)

    if missing:
        recos.append(f"Consider learning or highlighting: {', '.join(missing[:10])}")
    if skills_score < 50:
        recos.append('Add concrete projects and quantify achievements to boost relevance.')
    if skills_score < 30:
        recos.append('Tailor your resume section headers and keywords to the job description.')

    if not recos:
        recos.append('Great alignment. Ensure your accomplishments are clearly quantified.')

    return recos

