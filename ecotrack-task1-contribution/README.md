# EcoTrack — Requirements Analysis & System Architecture

Documentation deliverables for **Deliverable 1** of the EcoTrack project.

## Assigned contribution scope

The team responsibility mapping in the supplied project documentation assigns **Member 1 (Harsha)**:

- **Task 1.1 — Analyse Project Requirements and Define Application Scope**
- **Task 1.2 — Design System Architecture and Data Flow**

This repository isolates those two documentation deliverables from the completed team project.

## Contents

| File | Purpose |
|---|---|
| [`docs/requirements.md`](docs/requirements.md) | Problem statement, objectives, functional and non-functional requirements, application modules, and stated limitations for Task 1.1. |
| [`docs/architecture.md`](docs/architecture.md) | High-level component architecture, activity logging and carbon-calculation sequence, AI recommendation flow, and frontend/backend integration notes for Task 1.2. |
| [`docs/implementation-traceability.md`](docs/implementation-traceability.md) | Source-file references checked against the supplied frontend and backend archives. |

The architecture document contains Mermaid diagrams. GitHub renders Mermaid blocks directly in Markdown.

## Project overview

EcoTrack is an AI-assisted personal carbon-footprint tracking application. Its documented scope includes user accounts and profiles, activity logging across transportation/food/household energy, carbon-emission calculations, carbon budgets, achievements, analytics, and sustainability recommendations.

At a high level, the supplied implementation uses a React + TypeScript frontend, a Python Flask REST API, a service layer for application logic, and Firebase Firestore with a local JSON fallback. Optional external integrations include Groq for AI recommendations and Carbon Interface for supported external emission estimates.

## How to use this repository

1. Read [`docs/requirements.md`](docs/requirements.md) for the problem definition and scope.
2. Read [`docs/architecture.md`](docs/architecture.md) for component relationships and the main data flows.
3. Use [`docs/implementation-traceability.md`](docs/implementation-traceability.md) to see which files in the full team project support the documented architecture.

## Provenance and contribution boundary

The two task documents were present in the documentation ZIP supplied for review. Their task labels and the Member 1 responsibility assignment are preserved. The implementation-traceability file records project files inspected to validate the diagrams and descriptions.

This is a **documentation-focused contribution bundle**. It does not claim sole authorship of the full EcoTrack application or of implementation files created by other team members. Keep code ownership and commit attribution aligned with the work actually performed by each contributor.

## Suggested GitHub repository description

`EcoTrack Deliverable 1: project requirements analysis, application scope, system architecture, and data-flow documentation.`

## Suggested first commit

```bash
git init
git add README.md .gitignore docs/
git commit -m "docs: add EcoTrack requirements and architecture deliverables"
git branch -M main
# Add your own GitHub repository URL, then push:
git remote add origin <YOUR_GITHUB_REPOSITORY_URL>
git push -u origin main
```

Before publishing, confirm the repository contains only files you are permitted to share and that your team is comfortable with the attribution.
