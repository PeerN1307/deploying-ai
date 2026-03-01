import re

KNOWN_VACCINES = {"DPT", "DTaP", "OPV", "IPV", "MMR", "MR", "BCG", "Varicella"}

def parse_record_to_dict(text: str) -> dict:
    """
    Extract vaccine dose counts from text.
    Expected patterns like: 'DPT 3', 'OPV:4', 'MMR-1'
    """
    record = {}

    # Normalize separators
    cleaned = text.replace(",", " ").replace(";", " ")

    pattern = re.compile(r"\b([A-Za-z]+)\s*[:\-]?\s*(\d+)\b")

    for match in pattern.finditer(cleaned):
        vaccine = match.group(1).strip()
        dose = int(match.group(2))

        if vaccine in KNOWN_VACCINES:
            record[vaccine] = record.get(vaccine, 0) + dose

    return record