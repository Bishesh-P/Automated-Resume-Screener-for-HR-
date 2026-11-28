import re
from pathlib import Path

import pandas as pd

from .preprocess import normalize


class SkillExtractor:
    """Finds vocabulary skills in text that has already gone through prepare()."""

    def __init__(self, csv_path):
        df = pd.read_csv(Path(csv_path))
        self.alias2skill = {}
        for _, r in df.iterrows():
            names = [r["skill"]] + (str(r["aliases"]).split("|") if pd.notna(r["aliases"]) else [])
            for n in names:
                self.alias2skill[normalize(n)] = r["skill"]       # aliases normalised like the text
        alts = sorted(self.alias2skill, key=len, reverse=True)    # longest first: "sql server" before "sql"
        # boundaries stop "java" matching inside "javascript"; + # . are part of names (c++, c#, node.js)
        self.pattern = re.compile(r"(?<![a-z0-9+#.])(" + "|".join(re.escape(a) for a in alts) + r")(?![a-z0-9+#])")

    def extract(self, text: str) -> set:
        return {self.alias2skill[m] for m in self.pattern.findall(text)}