"""Base de conocimiento de la empresa (kb/*.md) con recuperación TF-IDF y citas."""
from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

from .classify import normalize

KB_DIR = Path(__file__).resolve().parent.parent / "kb"


@dataclass
class Article:
    id: str
    title: str
    lang: str
    text: str


def _words(t: str) -> list[str]:
    # raíz aproximada (5 letras) y sin palabras cortas: "viewing" ~ "viewings", "can"/"the" fuera
    return [w[:5] for w in re.findall(r"[a-z0-9]+", normalize(t)) if len(w) > 3]


def load(kb_dir: Path = KB_DIR) -> list[Article]:
    arts = []
    for p in sorted(kb_dir.glob("*.md")):
        raw = p.read_text(encoding="utf-8")
        title = raw.splitlines()[0].lstrip("# ").strip()
        lang = "en" if p.stem.endswith(".en") or p.stem.endswith("-en") else "es"
        arts.append(Article(id=p.stem.split("-")[0].upper(), title=title, lang=lang, text="\n".join(raw.splitlines()[1:]).strip()))
    return arts


class Retriever:
    def __init__(self, articles: list[Article]):
        self.articles = articles
        self.docs = [Counter(_words(a.title + " " + a.text)) for a in articles]
        n = len(articles)
        df = Counter(w for d in self.docs for w in d)
        self.idf = {w: math.log((n + 1) / (c + 1)) + 1 for w, c in df.items()}

    def _vec(self, counts: Counter) -> dict[str, float]:
        v = {w: c * self.idf.get(w, 0.0) for w, c in counts.items()}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {w: x / norm for w, x in v.items()}

    def search(self, query: str, lang: str, k: int = 1) -> list[tuple[Article, float]]:
        q = self._vec(Counter(_words(query)))
        scored = []
        for a, d in zip(self.articles, self.docs):
            if a.lang != lang:
                continue
            dv = self._vec(d)
            scored.append((a, sum(q.get(w, 0) * x for w, x in dv.items())))
        return sorted(scored, key=lambda x: -x[1])[:k]
