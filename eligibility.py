import json

def load_schemes():
    with open("schemes.json", "r", encoding="utf-8") as f:
        return json.load(f)

def validate(user, key, value):
    if value is None:
        return True

    if key.endswith("_min"):
        return user.get(key.replace("_min", 0)) >= value

    if key.endswith("_max"):
        return user.get(key.replace("_max", float("inf"))) <= value

    if key == "states_allowed":
        return user.get("state") in value

    return user.get(key) == value

def check_scheme(user, scheme):
    failures = []
    for rule, val in scheme["conditions"].items():
        if not validate(user, rule, val):
            failures.append(rule)
    return failures

def evaluate(user):
    eligible, not_eligible = [], []
    for scheme in load_schemes():
        failures = check_scheme(user, scheme)
        if not failures:
            eligible.append({
                "scheme": scheme["scheme_name"],
                "documents": scheme["documents"]
            })
        else:
            not_eligible.append({
                "scheme": scheme["scheme_name"],
                "failed_conditions": failures
            })
    return eligible, not_eligible
