
from fastapi import FastAPI
from pydantic import BaseModel
from review_engine.security_scanner import scan_security
from review_engine.performance_checker import scan_performance
from review_engine.complexity import estimate_complexity
from review_engine.suggestion_generator import suggest_fixes

app = FastAPI(title="AI Code Review Assistant")

class ReviewRequest(BaseModel):
    language: str
    filename: str
    code: str

@app.post("/review")
def review(req: ReviewRequest):
    security = scan_security(req.code, req.language)
    perf = scan_performance(req.code, req.language)
    complexity = estimate_complexity(req.code, req.language)
    suggestions = suggest_fixes(security, perf, complexity, req.language, req.filename)
    return {
        "security_findings": security,
        "performance_findings": perf,
        "complexity": complexity,
        "suggestions": suggestions,
    }
