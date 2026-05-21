# Implementation Plan: [FEATURE]

**Branch**: `[###-feature-name]` | **Date**: [DATE] | **Spec**: [link]
**Input**: Feature specification from `/specs/[###-feature-name]/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/plan-template.md` for the execution workflow.

## Summary

[Extract from feature spec: primary requirement + technical approach from research]

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.14
**Primary Dependencies**: Django 5, pytest-django, Ruff, ty, uv [add feature-specific dependencies or N/A]
**Storage**: [if applicable, e.g., PostgreSQL, CoreData, files or N/A]
**Testing**: pytest with `core.settings.tests` through pytest-django
**Target Platform**: Django web application/runtime container
**Project Type**: Django template web application
**Performance Goals**: [domain-specific, e.g., 1000 req/s, 10k lines/sec, 60 fps or NEEDS CLARIFICATION]
**Constraints**: Preserve settings split; use `uv`; keep auth/navigation backend-enforced; keep JS progressive; maintain accessible server-rendered UX
**Scale/Scope**: [domain-specific, e.g., 10k users, 1M LOC, 50 screens or NEEDS CLARIFICATION]

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- Settings boundary: Does the plan preserve `core/settings/base.py`, `local.py`,
  `tests.py`, and `production.py`, with production requiring explicit secure
  configuration?
- uv/tooling: Are all commands and dependency changes handled with `uv`, Ruff,
  `ty`, and pytest, with no alternate package manager, type checker, or `mypy`?
- Django conventions: Does the design use Django APIs for URLs, auth, settings,
  responses, forms, validation, and templates, without speculative apps or
  abstractions?
- Tests: Are focused tests planned under `tests/` for behavior changes using
  `core.settings.tests` through pytest-django?
- Production safety: Are environment-driven configuration, input validation,
  exception paths, and backend-enforced auth/navigation addressed?
- Accessible UX: Do template and `static/js/` changes preserve semantic,
  keyboard-friendly, progressively enhanced server-rendered flows?
- CI contract: Does the plan preserve Python 3.14, `uv sync --locked`, lint,
  `ty`, and pytest in GitHub Actions?

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
core/
├── settings/
├── urls.py
├── asgi.py
└── wsgi.py
templates/
├── base.html
└── ...
static/
└── js/
tests/
├── test_settings.py
└── test_views/
.github/
└── workflows/
    └── ci.yml
```

**Structure Decision**: [Document the selected structure and reference the real
directories captured above]

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| [e.g., 4th project] | [current need] | [why 3 projects insufficient] |
| [e.g., Repository pattern] | [specific problem] | [why direct DB access insufficient] |
