import os
import time
from typing import Literal
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from google import genai
from google.genai import types
from google.genai.errors import ServerError

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODELS_TO_TRY = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
]


class JobEvaluation(BaseModel):
    detected_language: str = Field(
        description="The original language of the job description (e.g., English, German, Japanese, Sinhala)."
    )
    translated_job_summary: str = Field(
        description="Concise English translation/summary of the role, location/visa rules, and key requirements."
    )
    decision: Literal["SUITABLE", "PARTIAL_MATCH", "NOT_SUITABLE"] = Field(
        description="Whether the candidate should apply for this job."
    )
    match_score: int = Field(
        ge=0, le=100, description="Suitability score from 0 to 100."
    )
    summary_reason: str = Field(
        description="Short English explanation of why this job fits or does not fit."
    )
    matching_skills: list[str] = Field(
        description="Skills and experience from the candidate profile that match the JD (in English)."
    )
    missing_skills_or_blockers: list[str] = Field(
        description="Missing technical skills, experience gaps, or location/visa blockers (in English)."
    )
    cv_tailoring_tips: list[str] = Field(
        description="Specific English keywords or bullet points to highlight if applying."
    )


def evaluate_job(job_description: str, profile_path: str = "my_profile.txt") -> JobEvaluation:
    with open(profile_path, "r", encoding="utf-8") as f:
        candidate_profile = f.read()

    prompt = f"""
You are an expert multilingual technical recruiter and career advisor.

Task:
1. Detect the language of the Job Description below.
2. If the Job Description is NOT in English, translate and understand all requirements, location/visa conditions, and responsibilities into clear English first.
3. Compare the Candidate Profile against the translated English Job Description and decide whether the job is suitable.
4. Write EVERY field in your JSON response strictly in clear, professional English.

Rules:
- Be realistic about required years of experience, mandatory location/visa/language constraints (for example, if a German or Japanese job strictly requires fluent C1/N1 local language skills that the candidate lacks, list that as a blocker).
- Do not invent skills the candidate does not have.

=== CANDIDATE PROFILE ===
{candidate_profile}

=== JOB DESCRIPTION (ANY LANGUAGE) ===
{job_description}
"""

    last_error = None
    for model_name in MODELS_TO_TRY:
        for attempt in range(2):
            try:
                response = client.models.generate_content(
                    model=model_name,
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=JobEvaluation,
                        temperature=0.2,
                    ),
                )
                return JobEvaluation.model_validate_json(response.text)
            except ServerError as err:
                last_error = err
                time.sleep(1.5 * (attempt + 1))

    raise RuntimeError(f"Gemini models temporarily unavailable: {last_error}")


if __name__ == "__main__":
    sample_german_jd = """
    Full-Stack Entwickler (Next.js / Node.js) - Remote
    Wir suchen einen Full-Stack Softwareentwickler mit Erfahrung in React, Next.js, TypeScript, Node.js und AWS.
    Anforderungen:
    - Mindestens 2 Jahre Berufserfahrung
    - Gute Kenntnisse in Docker, PostgreSQL und CI/CD
    - Englischsprachiges Team (Deutschkenntnisse sind ein Plus, aber kein Muss)
    """
    result = evaluate_job(sample_german_jd)
    print(f"Language   : {result.detected_language}")
    print(f"English JD : {result.translated_job_summary}")
    print(f"Decision   : {result.decision} ({result.match_score}/100)")
    print(f"Reason     : {result.summary_reason}")