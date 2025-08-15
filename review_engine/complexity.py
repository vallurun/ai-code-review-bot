
import re
def estimate_complexity(code: str, language: str):
    # Rough cyclomatic complexity proxy via branch keywords
    keywords = ['if', 'elif', 'for', 'while', 'case', 'catch', 'guard', 'switch', 'try']
    count = 1
    for kw in keywords:
        count += len(re.findall(r'\b' + kw + r'\b', code))
    return {"cyclomatic_proxy": count}
