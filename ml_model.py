import pandas as pd
from sklearn.linear_model import LogisticRegression
import joblib

df = pd.read_csv("training.csv")
X = df[["income", "documents_complete"]]
y = df["approved"]

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "approval_model.pkl")


def approval_probability(income, documents_complete):
    model = joblib.load("approval_model.pkl")
    prob = model.predict_proba([[income, documents_complete]])
    return round(prob[0][1] * 100, 2)

def predict_approval(user):
    income = user.get("income", 0)
    documents_complete = int(user.get("documents_complete", False))
    probability = approval_probability(income, documents_complete)
    return probability