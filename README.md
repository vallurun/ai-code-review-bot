
# AI Code Review Assistant

Automated, extensible code review service that flags security issues, complexity risks, and style problems across multiple languages.

**Why this matters (Apple Interlinked):** Shows AI-driven automation, framework design, secure defaults, and CI/CD integration.

## Features
- FastAPI microservice (`/review`) accepting raw code, language, and filename
- Pluggable rule engine (security, performance, complexity)
- AI-style suggestion generator (deterministic heuristics for demo; easily swappable with an LLM)
- GitHub Actions workflow to run checks on Pull Requests and upload a review report
- Dockerized; production-ready layout

## API
- `POST /review`
  ```json
  {"language":"python|java|swift|js","filename":"path/to/file.py","code":"<source code here>"}
  ```

## Quickstart
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
# POST to http://localhost:8000/review
```

## Docker
```bash
docker build -t ai-code-review-bot .
docker run -p 8000:8000 ai-code-review-bot
```

## CI (GitHub Actions)
- On each Pull Request, runs static checks and produces `review_report.json` as an artifact.

## Structure
```
main.py
review_engine/
  __init__.py
  security_scanner.py
  performance_checker.py
  complexity.py
  suggestion_generator.py
tools/
  ci_review.py
.github/workflows/code_review.yml
requirements.txt
Dockerfile
```
