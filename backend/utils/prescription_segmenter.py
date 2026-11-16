"""Conservative medicine entry grouping based on actual OCR lines."""
import re
from typing import Any

from utils.medicine_matcher import find_medicine_match

_PREFIX = re.compile(r"^\s*(?:tab(?:let)?|cap(?:sule)?|syp|syrup|inj(?:ection)?|drop)\.?\s*", re.I)
_HEADER = re.compile(r"^(?:prescription|patient|name|date|age|doctor|dr\.?|rx)\b", re.I)


def segment_prescription(text: str, medicines: list[dict[str, Any]]) -> list[dict[str, str]]:
    groups, current = [], None
    for line in (line.strip() for line in text.splitlines() if line.strip()):
        start = not _HEADER.match(line) and (_PREFIX.match(line) or (bool(re.search(r"[A-Za-z]", line)) and find_medicine_match(line, medicines, 90)["medicine"] is not None))
        if start:
            if current:
                groups.append(current)
            current = [line]
        elif current is not None:
            current.append(line)
    if current:
        groups.append(current)
    return [{"source_text": "\n".join(group), "candidate_line": group[0]} for group in groups] or ([{"source_text": text, "candidate_line": ""}] if text.strip() else [])
