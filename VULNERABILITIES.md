# Known Vulnerabilities in This Application

This application contains intentional security vulnerabilities for testing CodeGuardian.

## Vulnerability List

### 1. Hardcoded Secrets (CWE-798)
- **Location:** Line 8-9 in app.py
- **Severity:** HIGH
- **Description:** Secret keys and API keys hardcoded in source code

### 2. SQL Injection (CWE-89)
- **Location:** Line 19 in app.py (login function)
- **Severity:** CRITICAL
- **Description:** User input directly concatenated into SQL query

### 3. Cross-Site Scripting (XSS) (CWE-79)
- **Location:** Line 38 in app.py (search function)
- **Severity:** HIGH
- **Description:** User input rendered without escaping

### 4. Insecure Deserialization (CWE-502)
- **Location:** Line 46 in app.py (load_data function)
- **Severity:** CRITICAL
- **Description:** Pickle deserialization of untrusted data

### 5. Missing Authentication (CWE-306)
- **Location:** Line 52 in app.py (delete_user function)
- **Severity:** HIGH
- **Description:** Admin endpoint has no authentication

### 6. Debug Mode in Production (CWE-489)
- **Location:** Line 76 in app.py
- **Severity:** MEDIUM
- **Description:** Flask debug mode enabled with host='0.0.0.0'

## Expected Fixes

Each vulnerability should be fixed by CodeGuardian agent with:
- Proper input validation
- Parameterized queries
- Output escaping
- Authentication middleware
- Environment-based configuration
