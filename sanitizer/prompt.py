def sanitizer_prompt(raw_source_code: str) -> str:
    return f"""
        You are a Security and Code Quality Auditor. Analyze the following code for:
        1. Hardcoded secrets or sensitive information.
        2. Vulnerabilities (SQL injection, XSS, etc.).
        3. Non-standard or unsafe coding practices.
    
        Return your findings as a JSON object without any comment or clarification:
        {{"isSafe": boolean, "risks": ["list of risks"], "sanitizedSourceCode": "the code with placeholders or fixes"}}
    
        Code:
        {raw_source_code}
    """
