# Simplified Ontario minimum dose requirements
ONTARIO_REQUIRED_DOSES = {
    "Diphtheria": 5,
    "Tetanus": 5,
    "Pertussis": 5,
    "Polio": 4,
    "Measles": 2,
    "Mumps": 2,
    "Rubella": 1,
    "Varicella": 2,
    "Meningococcal-C": 1,
    "Meningococcal-ACYW": 1
}

# Mapping Indian vaccine names to Ontario categories
VACCINE_MAP = {
    "DPT": ["Diphtheria", "Tetanus", "Pertussis"],
    "DTaP": ["Diphtheria", "Tetanus", "Pertussis"],
    "OPV": ["Polio"],
    "IPV": ["Polio"],
    "MMR": ["Measles", "Mumps", "Rubella"],
    "MR": ["Measles", "Rubella"],
    "Varicella": ["Varicella"],
    "BCG": []
}


def assess_ontario_compliance(student_record: dict) -> dict:

    normalized_counts = {k: 0 for k in ONTARIO_REQUIRED_DOSES}

    for vaccine, doses in student_record.items():
        mapped = VACCINE_MAP.get(vaccine)

        if mapped:
            for target in mapped:
                normalized_counts[target] += doses

    missing = []
    extra = []

    for vaccine, required in ONTARIO_REQUIRED_DOSES.items():
        given = normalized_counts[vaccine]

        if given < required:
            missing.append(
                f"{vaccine}: needs {required - given} more dose(s)"
            )
        elif given > required:
            extra.append(
                f"{vaccine}: {given - required} extra dose(s)"
            )

    status = "Compliant" if not missing else "Non-compliant"

    return {
        "status": status,
        "missing": missing,
        "extra_doses": extra
    }
