from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from matcher import evaluate_job, JobEvaluation

app = FastAPI(title="Job Matcher Backend API")

# Allow requests from your Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

PROFILE_PATH = Path(__file__).parent / "my_profile.txt"


class EvaluateRequest(BaseModel):
    jobDescription: str


class ProfileUpdateRequest(BaseModel):
    content: str


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/evaluate", response_model=JobEvaluation)
def evaluate_endpoint(payload: EvaluateRequest):
    if not payload.jobDescription.strip():
        raise HTTPException(status_code=400, detail="Job description is required.")
    return evaluate_job(payload.jobDescription, str(PROFILE_PATH))


@app.get("/profile")
def get_profile():
    if not PROFILE_PATH.exists():
        return {"content": ""}
    return {"content": PROFILE_PATH.read_text(encoding="utf-8")}


@app.post("/profile")
def update_profile(payload: ProfileUpdateRequest):
    PROFILE_PATH.write_text(payload.content, encoding="utf-8")
    return {"saved": True}