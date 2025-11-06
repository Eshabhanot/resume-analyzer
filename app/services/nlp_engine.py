from typing import Set, List, Dict, Optional
import json
import os
import re

_LEXICON_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), '..', 'skills_lexicon.json')


def _load_lexicon() -> Set[str]:
    path = os.path.abspath(_LEXICON_PATH)
    if not os.path.exists(path):
        return set()
    with open(path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    entries = set()
    for item in data.get('skills', []):
        entries.add(item.lower())
    return entries


_SKILL_LEXICON = _load_lexicon()

_NORMALIZATION = {
    'node.js': 'node',
    'tf': 'tensorflow',
    'nlp': 'nlp',
    'js': 'javascript',
}


def _tokenize(text: str) -> List[str]:
    return re.findall(r"[A-Za-z][A-Za-z+.#-]*", text.lower())


def _normalize_token(token: str) -> str:
    t = token.strip().lower()
    return _NORMALIZATION.get(t, t)


def extract_skills(resume_text: str) -> Set[str]:
    if not resume_text:
        return set()
    tokens = [_normalize_token(t) for t in _tokenize(resume_text)]

    phrases = set()
    for i in range(len(tokens)):
        for n in (1, 2, 3):
            if i + n <= len(tokens):
                phrase = " ".join(tokens[i:i + n])
                phrases.add(phrase)

    if not _SKILL_LEXICON:
        return set(tokens)

    return {p for p in phrases if p in _SKILL_LEXICON}


def extract_degree(resume_text: str) -> Optional[str]:
    t = resume_text.lower()
    degree_priority = ['phd', 'master', 'bachelor', 'diploma']
    patterns = {
        'phd': [r'ph\.?d\.?', r'doctorate'],
        'master': [r"master'?s", r'\bm\.?sc\b', r'\bmsc\b', r'\bm\.?(tech|eng)\b', r'\bmca\b'],
        'bachelor': [r"bachelor'?s", r'\bb\.?sc\b', r'\bbsc\b', r'\bb\.?(tech|eng)\b', r'\bbe\b'],
        'diploma': [r'\bdiploma\b']
    }
    for level in degree_priority:
        for pat in patterns[level]:
            if re.search(pat, t):
                return level
    return None


def extract_years_experience(resume_text: str) -> int:
    t = resume_text.lower()
    years = 0
    for m in re.findall(r"(\d+)(?:\s*\+)?\s*(?:years|yrs)", t):
        years = max(years, int(m))
    # Also infer from patterns like "X years of experience in ..."
    return years

