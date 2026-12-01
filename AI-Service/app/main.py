from fastapi import FastAPI
from pydantic import BaseModel, Field
from app.services.sentiment_analyzer import analyze_text
app = FastAPI(title="InsightPulse AI Service", version="0.1.0")
class AnalyzeRequest(BaseModel):
    text: str = Field(min_length=1, max_length=5000)
@app.get("/health")
def health():
    return {"status":"healthy","service":"InsightPulse AI Service"}
@app.post("/analyze")
def analyze(payload: AnalyzeRequest):
    return analyze_text(payload.text)