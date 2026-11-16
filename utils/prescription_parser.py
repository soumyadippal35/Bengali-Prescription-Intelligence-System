import re


def extract_strength(text):

    pattern = (
        r"\b(\d+(?:\.\d+)?)\s*"
        r"(mg|g|ml|mcg)\b"
    )

    match = re.search(
        pattern,
        text,
        re.IGNORECASE
    )

    if match:

        return (
            f"{match.group(1)} "
            f"{match.group(2).lower()}"
        )

    return None


def extract_dosage(text):

    pattern = (
        r"\b([0-9]+)\s*"
        r"[-+/]\s*"
        r"([0-9]+)\s*"
        r"[-+/]\s*"
        r"([0-9]+)\b"
    )

    match = re.search(pattern, text)

    if match:

        return {
            "morning": match.group(1),
            "afternoon": match.group(2),
            "night": match.group(3)
        }

    return None


def extract_duration(text):

    pattern = (
        r"\b(\d+)\s*"
        r"(day|days|দিন)\b"
    )

    match = re.search(
        pattern,
        text,
        re.IGNORECASE
    )

    if match:

        return match.group(1)

    return None


def extract_structured_fields(text):
    dosage = extract_dosage(text)
    return {
        "strength": extract_strength(text),
        "morning": dosage["morning"] if dosage else None,
        "afternoon": dosage["afternoon"] if dosage else None,
        "night": dosage["night"] if dosage else None,
        "duration": extract_duration(text),
    }


def parse_prescription(
    text,
    medicine,
    confidence
):

    return {
        "medicine": medicine,
        "medicine_match_confidence": confidence,
        "strength": extract_strength(text),
        "dosage": extract_dosage(text),
        "duration": extract_duration(text)
    }
