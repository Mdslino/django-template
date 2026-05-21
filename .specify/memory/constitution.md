<!--
Sync Impact Report
Version change: template placeholders -> 1.0.0
Modified principles:
- PRINCIPLE_1_NAME -> I. Django Settings Boundaries
- PRINCIPLE_2_NAME -> II. uv-First Tooling
- PRINCIPLE_3_NAME -> III. Surgical Django Conventions
- PRINCIPLE_4_NAME -> IV. Test-Verified Behavior
- PRINCIPLE_5_NAME -> V. Production Safety and Security
Added sections:
- VI. Accessible Server-Rendered UX
- VII. CI as Contract
- Project Boundaries
- Development Workflow
Removed sections:
- Placeholder Section 2
- Placeholder Section 3
Templates requiring updates:
- .specify/templates/plan-template.md: updated
- .specify/templates/spec-template.md: updated
- .specify/templates/tasks-template.md: updated
- .specify/templates/checklist-template.md: reviewed, no change required
- .specify/templates/agent-file-template.md: reviewed, no change required
Runtime guidance requiring updates:
- README.md: reviewed, no change required
- AGENTS.md: reviewed, no change required
- CLAUDE.md: updated
- GEMINI.md: updated
- .github/copilot-instructions.md: updated
- .cursor/rules/project.mdc: updated
- .windsurfrules: updated
- .clinerules: updated
Command files:
- .specify/templates/commands/*.md: not present
Follow-up TODOs:
- TODO(RATIFICATION_DATE): confirm original adoption date
-->

# Django Template Constitution

## Core Principles

### I. Django Settings Boundaries

The settings split between `core/settings/base.py`, `local.py`, `tests.py`, and
`production.py` MUST be preserved. Local settings MAY provide developer-friendly
defaults, but production settings MUST require explicit secure configuration.
Secrets, credentials, production hostnames, OAuth secrets, database URLs, and
tokens MUST NOT be hardcoded in source files.

Rationale: this template is intended to be safe to start locally and explicit to
deploy. Settings drift or implicit production defaults make deployments brittle
and unsafe.

### II. uv-First Tooling

`uv` MUST be used for dependency management and Python command execution.
Dependency changes MUST update both `pyproject.toml` and `uv.lock` in the same
change. Alternate Python package managers and alternate type checkers MUST NOT
be introduced. Ruff MUST remain the linting and formatting tool, and `ty` MUST
remain the type checker. `mypy` MUST NOT be reintroduced.

Rationale: one package manager, one formatter/linter, and one type checker keep
the template predictable across local development and CI.

### III. Surgical Django Conventions

Changes MUST be small, focused, and idiomatic to this template. Implementations
MUST use Django framework APIs for URLs, authentication, settings, responses,
forms, validation, and templates. New apps, service layers, or abstractions MUST
NOT be added unless a feature clearly requires them. Migrations MUST be created
only when model changes require them.

Rationale: this repository is a template, so unnecessary structure becomes
future project baggage.

### IV. Test-Verified Behavior

Behavior changes MUST include focused tests under `tests/`. Tests MUST run with
`core.settings.tests` through pytest-django. Tests MUST verify user-visible
behavior, security-relevant behavior, or regression intent rather than
incidental implementation details. Contributors MUST run the smallest useful
tests while iterating and SHOULD run `make pipeline` before handoff when
feasible.

Rationale: focused tests protect template behavior without freezing internal
implementation choices.

### V. Production Safety and Security

Production settings MUST fail loudly when required secure configuration is
missing or unsafe. Environment-driven configuration MUST remain explicit. User
input MUST be validated at the form, serializer, or view boundary before use.
Broad exception handling MUST NOT be used unless the error path is intentional
and tested. Authentication and navigation protections MUST be enforced by the
backend; JavaScript MAY enhance those flows but MUST NOT replace core
authorization or routing protections.

Rationale: this template makes the secure path the normal path and exposes
misconfiguration before traffic reaches production.

### VI. Accessible Server-Rendered UX

Templates MUST use semantic HTML, labels for form controls, useful button text,
and keyboard-friendly flows. Static JavaScript in `static/js/` MUST be
progressive and defensive. Core authentication and navigation flows MUST work
without requiring JavaScript unless the backend enforces equivalent behavior.

Rationale: server-rendered flows stay resilient, accessible, and usable before
enhancements load.

### VII. CI as Contract

GitHub Actions MUST use Python 3.14. CI MUST install dependencies with
`uv sync --locked` and MUST run linting, `ty`, and pytest. CI failures MUST be
investigated and reported accurately. Checks MUST NOT be weakened to hide
failures.

Rationale: CI defines the minimum quality and compatibility contract for every
project generated from this template.

## Project Boundaries

Runtime defaults are `core.settings.local` for local development,
`core.settings.tests` for tests, and `core.settings.production` for production.
Templates live in `templates/`, static JavaScript lives in `static/js/`, tests
live in `tests/`, and CI lives in `.github/workflows/ci.yml`.

`AGENTS.md` is the canonical agent guidance file. Agent-specific compatibility
files MUST point back to `AGENTS.md` and MUST NOT duplicate guidance in ways that
can drift.

## Development Workflow

Plans and tasks MUST identify affected settings modules, templates, static
JavaScript, tests, and CI changes when relevant. Plans that add dependencies
MUST include both `pyproject.toml` and `uv.lock` updates. Plans that modify
production behavior MUST include explicit safety and failure-mode checks.

Use Makefile targets where feasible:

```bash
make install
make lint
make typecheck
make test
make pipeline
```

During implementation, run the smallest useful validation first. Before handoff,
run `make pipeline` when feasible; if it is not run, the handoff MUST state why
and list the checks that were run instead.

## Governance

This constitution applies to all future specs, plans, tasks, and
implementation. Any spec or plan that conflicts with this constitution MUST call
out the conflict and either revise the plan or propose a constitutional
amendment.

Amendments MUST update this file, include a Sync Impact Report, and review
dependent templates and guidance files for alignment. Versioning is semantic:
MAJOR for removing or redefining principles in a backward-incompatible way,
MINOR for adding principles or materially expanding requirements, and PATCH for
wording clarifications.

Compliance review is required during `/speckit.plan`, `/speckit.tasks`, and
implementation handoff. Unresolved violations MUST be recorded in the relevant
plan or task document with a simpler alternative and justification.

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE): confirm original adoption date | **Last Amended**: 2026-05-21
