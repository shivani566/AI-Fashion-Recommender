def style_balance_score(base_style, candidate_style):
    score = 1.0

    # -------- Formality --------
    if base_style["formality"] != candidate_style["formality"]:
        if "formal" in (base_style["formality"], candidate_style["formality"]):
            score -= 0.5
        else:
            score -= 0.2

    # -------- Fit --------
    if base_style["fit"] != candidate_style["fit"]:
        if "loose" in (base_style["fit"], candidate_style["fit"]) and \
           "slim" in (base_style["fit"], candidate_style["fit"]):
            score -= 0.4
        else:
            score -= 0.15

    # -------- Pattern --------
    if base_style["pattern"] != candidate_style["pattern"]:
        if base_style["pattern"] != "solid" and candidate_style["pattern"] != "solid":
            score -= 0.3

    return max(score, 0.0)

