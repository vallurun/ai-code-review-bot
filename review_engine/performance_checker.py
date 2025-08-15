
import re

def scan_performance(code: str, language: str):
    findings = []
    # Naive O(n^2) pattern: nested loops
    if re.search(r'for\s+.*:\s*\n\s*for\s+.*:', code):
        findings.append({"type": "perf_pattern", "description": "Possible O(n^2) nested loops", "span": None})
    # Inefficient string concatenation in Python
    if language.lower() == "python" and re.search(r'\w+\s*\+=\s*["\']', code):
        findings.append({"type": "perf_pattern", "description": "Repeated string concatenation; consider join()", "span": None})
    return findings
