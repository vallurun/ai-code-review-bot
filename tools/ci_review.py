
import json, pathlib
from review_engine.security_scanner import scan_security
from review_engine.performance_checker import scan_performance
from review_engine.complexity import estimate_complexity

code_samples = []
for p in pathlib.Path('.').rglob('*.py'):
    if p.name.endswith('.py') and 'venv' not in str(p):
        try:
            code_samples.append((str(p), p.read_text(encoding='utf-8', errors='ignore')))
        except Exception:
            pass

report = []
for fname, code in code_samples:
    sec = scan_security(code, "python")
    perf = scan_performance(code, "python")
    comp = estimate_complexity(code, "python")
    report.append({"file": fname, "security": sec, "performance": perf, "complexity": comp})

pathlib.Path('review_report.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
print("Saved review_report.json")
