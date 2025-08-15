
import re

def scan_security(code: str, language: str):
    findings = []
    # Naive secret patterns
    patterns = [
        (r'AKIA[0-9A-Z]{16}', 'Possible AWS Access Key'),
        (r'(?i)password\s*=\s*["\'][^"\']+["\']', 'Hardcoded password'),
        (r'(?i)api[_-]?key\s*=\s*["\'][^"\']+["\']', 'Hardcoded API key'),
    ]
    for pat, desc in patterns:
        for m in re.finditer(pat, code):
            findings.append({"type": "secret_leak", "description": desc, "span": [m.start(), m.end()]})
    # Unsafe calls
    lang = language.lower()
    if lang == "python":
        if "eval(" in code:
            findings.append({"type": "unsafe_call", "description": "Use of eval()", "span": None})
        if "pickle.load(" in code:
            findings.append({"type": "unsafe_call", "description": "Untrusted pickle.load()", "span": None})
    if lang == "java":
        if "Runtime.getRuntime().exec(" in code:
            findings.append({"type": "unsafe_call", "description": "Command execution via Runtime.exec", "span": None})
    if lang == "swift":
        if "system(" in code:
            findings.append({"type": "unsafe_call", "description": "Potential unsafe system() usage", "span": None})
    return findings
