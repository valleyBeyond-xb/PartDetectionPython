## Plan: LoginWidget Analysis

TL;DR: Inspect `login_widget.py` and the `LoginWidget` class to identify functional and UX bugs, add validation and error handling, introduce unit + GUI tests, harden threading & resource handling, and deliver a minimal example and acceptance criteria so implementers can complete fixes and CI integration confidently.

### 1) Short summary and goals
- Summary: Review and improve the PyQt5 `LoginWidget` in `login_widget.py` for correctness, robustness, testability, and UX quality.
- Goals:
  - Ensure correct signal/slot usage, no UI freezes, and safe handling of credentials.
  - Add input validation, clear error feedback, keyboard accessibility, and predictable focus/flow.
  - Add automated tests (unit + GUI) and a minimal example demonstrating usage.
  - Produce measurable acceptance criteria and small follow-up suggestions.

### 2) Explicit assumptions
- The project root is `app/` and `login_widget.py` contains a `LoginWidget` class (importable as `from login_widget import LoginWidget`).
- The code targets PyQt5 (PyQt6 differences are out of scope unless found).
- No external authentication API is required for basic validation tests (we’ll mock any external auth).
- Test framework: implementers can add pytest and pytest-qt; none may be currently present.
- No secrets or production credential stores will be accessed during tests.
- Work is limited to the UI component and its direct integrations (not full backend auth).

### 3) Concrete, ordered tasks (code fixes, robustness, API/UX, tests, example)
1. Inspect and document current behavior (15–30m)
   - Open `login_widget.py` and read definitions for `LoginWidget` and any helper symbols.
   - Note: file path `login_widget.py`, symbol `LoginWidget`.
   - Produce a short internal notes file listing observed issues and assumptions.
2. Static checks and quick lint/type fixes (20–40m)
   - Run static analysis (flake8/pyflakes/mypy if available) and fix obvious style or import errors in `login_widget.py`.
   - Add type hints to public methods on `LoginWidget`.
3. Input validation and sanitization (30–60m)
   - Ensure username and password fields are validated for emptiness and max length.
   - Normalize Unicode inputs; trim whitespace where sensible.
   - Add clear error messages exposed via a label or message area on the widget.
4. Signal/slot and threading hardening (45–90m)
   - Ensure long-running auth calls are executed off the GUI thread (QThread or QRunnable).
   - Add a visual busy indicator (disabled inputs or spinning indicator) during auth.
   - Make sure signals emitted by worker threads are connected to slots using Qt-safe mechanisms.
5. Keyboard and UX improvements (20–40m)
   - Make Enter/Return activate the login attempt when focus is in password or username.
   - Ensure Tab ordering is logical and initial focus is on username.
   - Provide a clear error/info area and reset it on subsequent input.
6. Error handling and retry behavior (30–60m)
   - Catch and present network/auth exceptions in a user-friendly way.
   - Add a minimal retry/backoff policy for transient errors (configurable).
   - Avoid infinite retry loops in the UI.
7. Security hygiene (15–30m)
   - Avoid printing passwords to logs; remove debug leaks.
   - Ensure password widget uses echo mode for secrecy and does not store plaintext longer than needed.
8. Add automated tests (unit + GUI) (2–4 hours)
   - Unit tests for validation logic and utility functions in `login_widget.py`.
   - GUI tests using pytest-qt (or QTest) for:
     - Focus order and Enter-to-submit behavior.
     - Showing error messages on invalid inputs.
     - Non-blocking behavior during simulated long auth (mocked).
   - Mock external auth calls to simulate success, failure, and network delays.
9. Minimal example usage and README entry (15–30m)
   - Add a short example script `examples/run_login_widget.py` (or document usage) demonstrating import, instantiation, and running within a QApplication.
   - Add a single-paragraph entry to `程序运行说明文档.txt` or new README snippet showing how to run the example.
10. CI and requirements update (30–60m)
    - Add/adjust `requirements.txt` to include test deps (pytest, pytest-qt).
    - Add a simple CI job (optional) or a local test command to run the tests.
11. Final verification and acceptance checklist (20–40m)
    - Run tests, lint, and manually exercise the example. Fix regressions.

### 4) Edge cases to test (at least 6)
1. Empty username and/or password: widget must show validation error and not attempt auth.
2. Extremely long input strings (10k+ chars): UI must not crash or freeze; inputs truncated/validated.
3. Unicode / non-ASCII credentials: widget must accept wide characters and display errors correctly.
4. Rapid repeated submits (user spams Enter/click): only one auth attempt runs; UI remains consistent.
5. Simulated slow auth (10+ second delay): UI must remain responsive; busy indicator shown; cancel/retry works.
6. Authentication service failure (network error / exception): clear friendly error message, no unhandled exceptions.
7. Partial resource failure (missing font or icon file referenced by widget): widget should still render gracefully.
8. PyQt version mismatch minor differences (signals/slot names, echo mode): verify basic behavior under PyQt5; document PyQt6 differences.
9. Interrupted thread or worker crash: widget recovers and re-enables controls.
10. Injection-like inputs (special characters): ensure inputs are treated as strings; do not execute or log raw input.

### 5) Expected outputs and success criteria
- Code health:
  - No new syntax errors; all edited files pass flake8/basic lint rules.
  - Type hints added for public APIs in `LoginWidget`.
- Tests:
  - Unit + GUI tests added and green locally via pytest. Minimum: widget validation tests, one GUI Enter-to-submit, one non-blocking test.
  - Target: 3+ focused tests covering validation, threading, and UX behaviors.
- Runtime behavior:
  - Enter key submits when appropriate.
  - Long auth tasks run off main thread; UI stays responsive.
  - On invalid input, a visible error message appears and inputs remain interactive.
  - No plaintext passwords are written to logs or stdout by default.
- Acceptance mapping:
  - Task 1–3: Done when `login_widget.py` has updated validation and a short internal docs note.
  - Task 4–6: Done when a simulated long auth test proves no UI freeze and errors are shown for failures.
  - Task 8: Done when pytest runs and all added tests pass on a developer machine.
  - Task 9: Done when an example script runs and shows the widget in a standalone app.
- Quality thresholds:
  - All tests pass; no uncaught exceptions in UI during tested scenarios.
  - Manual smoke test: login form behaves as expected in 90% of sampled edge cases above.

### 6) Estimated time by task (rough)
- Inspect & document: 15–30 minutes
- Static checks + lint fixes: 20–40 minutes
- Validation & sanitization: 30–60 minutes
- Threading & signal fixes: 45–90 minutes
- Keyboard & UX tweaks: 20–40 minutes
- Error handling & retry logic: 30–60 minutes
- Security hygiene: 15–30 minutes
- Tests (unit + GUI): 2–4 hours
- Minimal example & docs: 15–30 minutes
- Requirements/CI tweaks: 30–60 minutes
- Final verification & polish: 20–40 minutes
Estimated total: 6–10 hours (developer experienced with PyQt and pytest-qt).

### 7) Suggested follow-ups and optional enhancements
- Accessibility audit: screen reader labels, contrast, keyboard-only navigation.
- Add integration tests that exercise end-to-end auth with a local mock server.
- Support OAuth/social logins with separate flows and secure token handling.
- Add themes and high-DPI asset support; handle missing resources gracefully.
- Centralize auth logic behind an interface so widget uses an injectable AuthService (improves testability).
- Add telemetry (opt-in) for login failures to help triage UX issues (be mindful of privacy).

Further question / clarifying options:
1. Do you want tests to use pytest-qt (recommended) or plain QTest? Option A: pytest-qt (easier integration); Option B: QTest (no pytest dep).
2. Should we mock the project's actual authentication backend for tests, or implement a small in-memory mock service? Option A: mock the backend calls (fast); Option B: implement a tiny fake service (better integration).
