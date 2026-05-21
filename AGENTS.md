# Agent Instructions

This repository is a Django template. Use these instructions for Codex, Claude,
Gemini, GitHub Copilot, Cursor, Windsurf, Cline, and any other AI coding agent
working in this project.

## Project Shape

- Python/Django project managed with `uv`.
- App settings live under `core/settings/`.
- Runtime defaults:
  - local development: `core.settings.local`
  - tests: `core.settings.tests`
  - production: `core.settings.production`
- Templates live in `templates/`.
- Static JavaScript lives in `static/js/`.
- Tests live in `tests/`.
- CI lives in `.github/workflows/ci.yml`.

## Tooling

- Use `uv` for dependency management and command execution.
- Use Ruff for linting and formatting.
- Use `ty` for type checking. Do not reintroduce `mypy`.
- Use pytest with pytest-django for tests.
- CI runs on Python 3.14.

Prefer the Makefile targets:

```bash
make install
make lint
make typecheck
make test
make pipeline
```

Equivalent direct commands:

```bash
uv sync
uv run ruff check .
uv run ruff format --check .
uv run ty check
uv run pytest -n auto tests/ -vv
```

Use `make pipeline` before handing off changes when feasible. It runs lint,
type check, and tests.

## Code Style

- Keep changes small and focused.
- Follow existing Django conventions in this template.
- Prefer simple Django settings and explicit environment-variable configuration.
- Keep strings single-quoted in Python, matching the Ruff formatter config.
- Do not add large abstractions unless they reduce real duplication or clarify a
  repeated project pattern.
- Do not commit generated caches, virtual environments, coverage output, or local
  database files.

## Best Practices

- Read the relevant files before editing. Do not assume structure from another
  Django project.
- Prefer existing project commands and patterns over introducing new tooling.
- Keep dependency changes intentional. When changing dependencies, update
  `pyproject.toml` and `uv.lock` together.
- Make migrations only when model changes require them.
- Keep configuration environment-driven. Do not hardcode production hostnames,
  credentials, tokens, secret keys, database URLs, or OAuth secrets.
- Preserve the split between local, test, and production settings.
- Use Django helpers and framework APIs instead of ad hoc request, response,
  authentication, or URL handling.
- Validate user input at the form, serializer, or view boundary before using it.
- Avoid broad exception handling. Catch specific exceptions and keep error paths
  visible in tests when behavior matters.
- Keep templates simple. Move repeated or complex presentation logic into
  context processors, template tags, forms, or views as appropriate.
- Keep static JavaScript progressive and defensive. Do not require JavaScript for
  core authentication or navigation flows unless the backend also enforces the
  same behavior.
- Prefer accessible HTML: semantic elements, labels for form controls, useful
  button text, and keyboard-friendly interactions.
- Add tests for regressions and user-visible behavior. Prefer small, focused
  tests over large tests that assert unrelated details.
- Run the smallest useful check while iterating, then `make pipeline` before
  handing off broader changes.
- If a CI failure appears unrelated to the change, investigate and report it
  clearly instead of papering over it.

## Operating Rules

### Rule 1 - Think Before Coding

State assumptions explicitly. If uncertain, ask rather than guess.
Present multiple interpretations when ambiguity exists.
Push back when a simpler approach exists.
Stop when confused. Name what's unclear.

### Rule 2 - Simplicity First

Minimum code that solves the problem. Nothing speculative.
No features beyond what was asked. No abstractions for single-use code.
Test: would a senior engineer say this is overcomplicated? If yes, simplify.

### Rule 3 - Surgical Changes

Touch only what you must. Clean up only your own mess.
Don't "improve" adjacent code, comments, or formatting.
Don't refactor what isn't broken. Match existing style.

### Rule 4 - Goal-Driven Execution

Define success criteria. Loop until verified.
Don't follow steps. Define success and iterate.
Strong success criteria let you loop independently.

### Rule 5 - Use the Model Only for Judgment Calls

Use me for: classification, drafting, summarization, extraction.
Do NOT use me for: routing, retries, deterministic transforms.
If code can answer, code answers.

### Rule 6 - Token Budgets Are Not Advisory

Per-task: 4,000 tokens. Per-session: 30,000 tokens.
If approaching budget, summarize and start fresh.
Surface the breach. Do not silently overrun.

### Rule 7 - Surface Conflicts, Don't Average Them

If two patterns contradict, pick one (more recent / more tested).
Explain why. Flag the other for cleanup.
Don't blend conflicting patterns.

### Rule 8 - Read Before You Write

Before adding code, read exports, immediate callers, shared utilities.
"Looks orthogonal" is dangerous. If unsure why code is structured a way, ask.

### Rule 9 - Tests Verify Intent, Not Just Behavior

Tests must encode WHY behavior matters, not just WHAT it does.
A test that can't fail when business logic changes is wrong.

### Rule 10 - Checkpoint After Every Significant Step

Summarize what was done, what's verified, what's left.
Don't continue from a state you can't describe back.
If you lose track, stop and restate.

### Rule 11 - Match the Codebase's Conventions, Even if You Disagree

Conformance > taste inside the codebase.
If you genuinely think a convention is harmful, surface it. Don't fork silently.

### Rule 12 - Fail Loud

"Completed" is wrong if anything was skipped silently.
"Tests pass" is wrong if any were skipped.
Default to surfacing uncertainty, not hiding it.

## Django Guidance

- Use `core.settings.tests` for pytest.
- Keep production-only safety checks in `core/settings/production.py`.
- Keep local developer conveniences in `core/settings/local.py`.
- Keep test-only overrides in `core/settings/tests.py`.
- Do not put secrets or real credentials in source files.
- Local defaults may be development-safe, but production must require explicit
  secure values.

## Tests

- Add or update tests for behavior changes.
- Prefer focused Django view/unit tests under `tests/`.
- Use pytest fixtures such as `client` where appropriate.
- Run at least the affected tests. Run `make pipeline` for broader changes.

## CI

The GitHub Actions workflow must:

- use Python 3.14
- install dependencies with `uv sync --locked`
- run lint
- run `ty`
- run pytest

If changing dependencies, update `uv.lock`.

## Agent-Specific Files

This repository includes compatibility instruction files for common agents:

- `AGENTS.md` for Codex and other agents that read AGENTS files
- `CLAUDE.md` for Claude Code
- `GEMINI.md` for Gemini CLI
- `.github/copilot-instructions.md` for GitHub Copilot
- `.cursor/rules/project.mdc` for Cursor
- `.windsurfrules` for Windsurf
- `.clinerules` for Cline

Keep `AGENTS.md` as the canonical version. Other files should point back here
instead of drifting into separate guidance.
