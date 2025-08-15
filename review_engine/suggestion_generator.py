
def suggest_fixes(security, performance, complexity, language, filename):
    suggestions = []
    for f in security:
        if f['type'] == 'secret_leak':
            suggestions.append(f"Rotate credentials and replace hardcoded secrets in {filename} with a secret manager.")
        if f['type'] == 'unsafe_call':
            suggestions.append("Avoid unsafe APIs (e.g., eval, Runtime.exec). Use vetted libraries or sandboxing.")
    for f in performance:
        if 'O(n^2)' in f.get('description', ''):
            suggestions.append("Reduce nested loops using hashing/sorting; target O(n log n) or O(n).")
        if 'string concatenation' in f.get('description', ''):
            suggestions.append("Use list accumulation and ''.join(...) for efficient string building.")
    if complexity['cyclomatic_proxy'] > 20:
        suggestions.append("Refactor into smaller pure functions to reduce complexity and improve testability.")
    if not suggestions:
        suggestions.append("No issues detected by heuristics. Add tests and docstrings for maintainability.")
    return suggestions
