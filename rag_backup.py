"""RAG layer.

Knowledge sources that get indexed
  1. knowledge/*.md      – curated personal-finance guidance (split by '## ' headings)
  2. the user's own data – per-month summaries, per-category history, budgets, biggest expenses

Retrieval = TF-IDF (scikit-learn, bigrams) + cosine similarity. It is fast, dependency-light and works
offline. 'Pinned' chunks (current month, last month, budget status, biggest expenses) are ALWAYS sent,
because small local models do much better when the most relevant facts are guaranteed to be in context.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from . import analytics as A
from .llm import SYSTEM_PROMPT

KB_DIR = Path(__file__).resolve().parent.parent / "knowledge"


@dataclass
class Chunk:
    text: str
    source: str
    score: float = 0.0
    pinned: bool = False


def inr(x: float) -> str:
    x = int(round(x))
    s = str(abs(x))
    if len(s) > 3:
        head, tail = s[:-3], s[-3:]
        head = re.sub(r"(\d)(?=(\d\d)+$)", r"\1,", head)
        s = f"{head},{tail}"
    return f"{'-' if x < 0 else ''}₹{s}"


def _knowledge_chunks() -> list[Chunk]:
    chunks: list[Chunk] = []
    for p in sorted(KB_DIR.glob("*.md")):
        title, buf = p.stem, []
        for line in p.read_text(encoding="utf-8").splitlines():
            if line.startswith("## "):
                if buf:
                    chunks.append(Chunk(" ".join(buf).strip(), f"knowledge/{p.name}"))
                buf = [line[3:].strip() + "."]
            elif line.strip() and not line.startswith("# "):
                buf.append(line.strip())
        if buf:
            chunks.append(Chunk(" ".join(buf).strip(), f"knowledge/{p.name}"))
    return chunks


def _data_chunks(df: pd.DataFrame, budgets: dict[str, float]) -> tuple[list[Chunk], list[Chunk]]:
    """Returns (pinned_chunks, searchable_chunks) built from the user's transactions."""
    pinned: list[Chunk] = []
    searchable: list[Chunk] = []
    ms = A.monthly_summary(df)
    months = list(ms["month"])
    cur_m = months[-1]
    prev_m = months[-2] if len(months) > 1 else None

    def month_text(m: pd.Timestamp, label: str) -> str:
        r = ms[ms["month"] == m].iloc[0]
        cb = A.category_breakdown(df, m)
        cats = ", ".join(f"{c.category} {inr(c.amount)}" for c in cb.itertuples())
        return (f"{label} ({m.strftime('%B %Y')}): income {inr(r.income)}, total expenses {inr(r.expense)}, "
                f"savings {inr(r.savings)}, savings rate {r.savings_rate:.1f}%. Spending by category: {cats}. "
                f"Top spending category: {cb.iloc[0].category if len(cb) else 'n/a'}.")

    pinned.append(Chunk(month_text(cur_m, "THIS MONTH / CURRENT MONTH"), "your data: this month", pinned=True))
    if prev_m is not None:
        pinned.append(Chunk(month_text(prev_m, "LAST MONTH / PREVIOUS MONTH"), "your data: last month", pinned=True))

    st = A.budget_status(df, budgets, cur_m)
