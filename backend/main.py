import json
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from agents.orchestrator import Orchestrator

app = FastAPI()
orchestrator = Orchestrator()

class TestRequest(BaseModel):
    url: str

@app.post("/run-test")
def run_test(req: TestRequest, background_tasks: BackgroundTasks):
    background_tasks.add_task(orchestrator.run, req.url)
    return {"status": "started", "message": "Agents are working in the background."}

@app.get("/report")
def get_report():
    try:
        with open("artifacts/report.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"status": "processing", "message": "Report not ready yet."}