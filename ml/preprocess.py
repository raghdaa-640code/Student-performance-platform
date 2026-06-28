# =========================
# 1. Mapping Dictionaries
# =========================

FAMILY_SUPPORT_MAP = {
    "low": 1,
    "medium": 2,
    "high": 3
}

DISCIPLINE_MAP = {
    "low": 1,
    "medium": 2,
    "high": 3
}

STUDY_STYLE_MAP = {
    "reading": 1,
    "visual": 2,
    "practice": 3
}


# =========================
# 2. SAFE CONVERTER FUNCTION
# =========================

def safe_float(value, default=0.0):
    """
    Prevent None / string errors
    """
    try:
        return float(value)
    except (TypeError, ValueError):
        return default


# =========================
# 3. MAIN PREPROCESSING FUNCTION
# =========================

def preprocess_input(data: dict):
    """
    Convert raw user/wizard input into ML-ready feature vector
    """

    return [

        # =========================
        # Academic Features
        # =========================
        safe_float(data.get("study_hours")),
        safe_float(data.get("attendance")),
        safe_float(data.get("assignment_completion")),

        # =========================
        # Lifestyle Features
        # =========================
        safe_float(data.get("sleep_hours")),
        safe_float(data.get("social_media_hours")),
        safe_float(data.get("exercise_hours")),

        # =========================
        # Encoded Categorical Features
        # =========================
        FAMILY_SUPPORT_MAP.get(data.get("family_support", "medium"), 2),
        DISCIPLINE_MAP.get(data.get("discipline", "medium"), 2),
        STUDY_STYLE_MAP.get(data.get("study_style", "reading"), 1),
    ]