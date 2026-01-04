from fastapi import FastAPI
from eligibility import evaluate

app = FastAPI(title="Gov Scheme Eligibility API")

@app.post("/check-eligibility")
def check_eligibility(user: dict):
    eligible, not_eligible = evaluate(user)
    return {
        "eligible_schemes": eligible,
        "not_eligible_schemes": not_eligible
    }
