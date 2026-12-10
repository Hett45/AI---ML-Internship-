from .data_loader import NUMERIC

def analyze_profile(profile, reference):
    """Descriptive quartile rules, not an ML model or causal advice."""
    strong, improve = [], []
    for col in NUMERIC:
        value = float(profile[col])
        q1, q3 = reference[col].quantile([.25, .75])
        if value >= q3:
            strong.append(f"{col}: at or above the dataset upper quartile ({q3:.1f}%).")
        elif value < q1:
            improve.append(f"{col}: below the dataset lower quartile ({q1:.1f}%); consider targeted study or test preparation.")
    if profile["workex"] == "Yes":
        strong.append("Reported work experience provides practical exposure.")
    else:
        improve.append("Consider an internship or work experience to build practical exposure.")
    return {"Strong Areas": strong, "Areas to Improve": improve,
            "General Recommendations": ["Practise interviews and aptitude exercises; seek feedback on projects.",
                "These are simple dataset-relative rules. Historical grades may not be changeable; no recommendation guarantees placement."]}
