"""Safe OCR cleanup: preserves values such as 1-0-1 unchanged."""
import re
import unicodedata


def normalize_ocr_text(text: str | None) -> str:
    if not text:
        return ""
    clean = unicodedata.normalize("NFKC", text).replace("\r\n", "\n").replace("\r", "\n")
    lines = [re.sub(r"[\t \f\v]+", " ", line).strip() for line in clean.split("\n")]
    output: list[str] = []
    for line in lines:
        if line or (output and output[-1]):
            output.append(line)
    return "\n".join(output).strip()
