from fastapi import FastAPI
import pandas as pd

app = FastAPI()

data = {
    "Issue": [
        "Voice issue",
        "Call disconnect",
        "Agent login failure",
        "Network latency"
    ],
    "Status": [
        "Resolved",
        "Investigating",
        "Resolved",
        "Monitoring"
    ]
}

df = pd.DataFrame(data)

@app.get("/")
def home():
    return {"message": "AI Operations Copilot Running"}

@app.get("/issues")
def get_issues():
    return df.to_dict(orient="records")