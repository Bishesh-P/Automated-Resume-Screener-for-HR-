import re
import unicodedata

HEADINGS = ["Professional Summary", "Summary", "Highlights", "Core Qualifications", "Qualifications",
            "Technical Skills", "Skills", "Professional Experience", "Work Experience", "Experience",
            "Education", "Accomplishments", "Certifications", "Projects", "Career Overview", "Objective"]

# a heading glued straight onto the next word, e.g. "SummaryHighly" or "Summary5 years"
_glued = re.compile(r"\b(" + "|".join(sorted(HEADINGS, key=len, reverse=True)) + r")(?=[A-Z0-9])")


def split_glued_headings(text: str) -> str:
    return _glued.sub(r"\n\1\n", text)


def normalize(text: str) -> str:
    """Lowercase; hyphens and slashes become spaces ("multi-agent" == "multi agent")."""
    text = unicodedata.normalize("NFKC", text).lower()
    text = re.sub(r"[-_/\u2013\u2014]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def prepare(text: str) -> str:
    # split headings BEFORE lowercasing, because the pattern depends on capital letters
    return normalize(split_glued_headings(text))