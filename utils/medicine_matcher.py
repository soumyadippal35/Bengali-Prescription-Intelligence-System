"""Local academic medicine-dataset utilities for BPIS v0.1 and v0.2."""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Iterable

import pandas as pd
from rapidfuzz import fuzz


def _alternatives(value: Any) -> list[str]:
    if value is None or pd.isna(value):
        return []
    return [item.strip() for item in re.split(r"[|;,]", str(value)) if item.strip()]


def load_medicine_records(file_path: str | Path) -> list[dict[str, Any]]:
    data = pd.read_csv(file_path)
    if "medicine_name" not in data.columns:
        raise ValueError("Medicine dataset must contain a medicine_name column.")
    return [
        {
            "medicine_name": str(row["medicine_name"]).strip(),
            "alternative_names": _alternatives(row.get("alternative_names")),
            "category": None if pd.isna(row.get("category")) else str(row.get("category")).strip(),
        }
        for _, row in data.dropna(subset=["medicine_name"]).iterrows()
    ]


def load_medicine_dataset(file_path: str | Path) -> list[str]:
    """Keep the list return value expected by Streamlit v0.1."""
    return [record["medicine_name"] for record in load_medicine_records(file_path)]


def _records(medicines: Iterable[str | dict[str, Any]]) -> list[dict[str, Any]]:
    return [
        {"medicine_name": item, "alternative_names": [], "category": None}
        if isinstance(item, str)
        else {"medicine_name": str(item["medicine_name"]), "alternative_names": list(item.get("alternative_names", [])), "category": item.get("category")}
        for item in medicines
    ]


def find_medicine_match(text: str, medicines: Iterable[str | dict[str, Any]], threshold: int = 78) -> dict[str, Any]:
    records, source = _records(medicines), (text or "").strip()
    if not source:
        return {"medicine": None, "confidence": 0, "match_type": "unmatched", "category": None}
    for record in records:
        for candidate in [record["medicine_name"], *record["alternative_names"]]:
            if re.search(rf"(?<![A-Za-z]){re.escape(candidate)}(?![A-Za-z])", source, re.I):
                return {"medicine": record["medicine_name"], "confidence": 100, "match_type": "exact" if candidate.lower() == record["medicine_name"].lower() else "alternative", "category": record["category"]}
    score, winner = 0.0, None
    for line in filter(None, (line.strip() for line in source.splitlines())):
        for record in records:
            for candidate in [record["medicine_name"], *record["alternative_names"]]:
                candidate_score = fuzz.partial_ratio(candidate.lower(), line.lower())
                if candidate_score > score:
                    score, winner = candidate_score, record
    if winner and score >= threshold:
        return {"medicine": winner["medicine_name"], "confidence": round(score, 1), "match_type": "fuzzy", "category": winner["category"]}
    return {"medicine": None, "confidence": round(score, 1), "match_type": "unmatched", "category": None}


def find_medicine_in_text(text, medicine_list, threshold=75):
    """v0.1-compatible wrapper."""
    result = find_medicine_match(text, medicine_list, threshold)
    return result["medicine"], result["confidence"]
