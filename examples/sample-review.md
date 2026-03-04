# Code Review Report: example-app
*Generated: 2026-03-04 12:00*

**Total findings:** 4

## Summary

- **HIGH**: 1
- **MEDIUM**: 2
- **LOW**: 1

## Findings

### 1. [HIGH] SQL Injection via string concatenation
**File:** `db/queries.py` (lines 23-25)
**Category:** security

User input is concatenated directly into SQL query string without sanitization, allowing arbitrary SQL execution.

**Suggestion:** Use parameterized queries: `cursor.execute("SELECT * FROM users WHERE id = %s", (user_id,))`

### 2. [MEDIUM] Unclosed database connection
**File:** `db/queries.py` (lines 10-30)
**Category:** bugs

Database connection opened in `get_user()` is never closed on the error path, causing connection pool exhaustion under load.

**Suggestion:** Use a context manager (`with` statement) or try/finally to ensure the connection is always closed.

### 3. [MEDIUM] Off-by-one in pagination
**File:** `api/views.py` (lines 45-48)
**Category:** bugs

Pagination logic uses `range(1, total_pages)` which skips the last page of results.

**Suggestion:** Change to `range(1, total_pages + 1)` to include all pages.

### 4. [LOW] Single-letter variable names
**File:** `utils/helpers.py` (lines 8-12)
**Category:** style

Variables `x`, `y`, `d` don't convey their purpose, reducing readability.

**Suggestion:** Rename to descriptive names like `latitude`, `longitude`, `distance`.
