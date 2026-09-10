import pandas as pd
from rapidfuzz import fuzz


def load_medicine_dataset(file_path):

    data = pd.read_csv(file_path)

    medicines = (
        data["medicine_name"]
        .dropna()
        .astype(str)
        .tolist()
    )

    return medicines


def find_medicine_in_text(
    text,
    medicine_list,
    threshold=75
):

    if not text:
        return None, 0

    text_lower = text.lower()

    # First try exact matching
    for medicine in medicine_list:

        if medicine.lower() in text_lower:
            return medicine, 100

    # Then fuzzy matching
    best_medicine = None
    best_score = 0

    for line in text.splitlines():

        line = line.strip()

        if not line:
            continue

        for medicine in medicine_list:

            score = fuzz.partial_ratio(
                medicine.lower(),
                line.lower()
            )

            if score > best_score:

                best_score = score
                best_medicine = medicine

    if best_score >= threshold:

        return best_medicine, best_score

    return None, best_score