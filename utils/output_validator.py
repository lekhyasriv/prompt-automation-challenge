
REQUIRED_SECTIONS = {
    "ecommerce": [
        "feasibility",
        "examples",
        "risk",
        "conclusion"
    ],
    "medical": [
        "feasibility",
        "advantages",
        "disadvantages",
        "risk",
        "conclusion"
    ],
    "quantum": [
        "introduction",
        "low criticality",
        "medium criticality",
        "high criticality",
        "risk",
        "conclusion"
    ]
}


def validate_output(task_name, output):

    if not isinstance(output, str):
        return False, ["Output is not a string"]

    if len(output.strip()) < 150:
        return False, ["Output is too short"]

    normalized = output.lower().replace("-", " ")

    required = REQUIRED_SECTIONS.get(task_name)

    if required is None:
        return False, ["Unknown task name"]

    missing = [
        section for section in required
        if section not in normalized
    ]

    if missing:
        return False, missing

    return True, []
