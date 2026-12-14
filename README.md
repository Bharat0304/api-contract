# API Contract Studio

> **"Catch Breaking API Changes Before They Reach Production."**

API Contract Studio is an open-source platform for defining, validating, testing, comparing, and monitoring API contracts. It detects breaking changes before deployment, validates API implementations against OpenAPI specifications, and integrates contract validation directly into CI/CD pipelines.

## Screenshots

### 1. Login

The authentication screen with dark-themed branding — email/password form with role-based access to the contract governance workspace.

![Login](docs/screenshots/01-login.png)

### 2. Governance Dashboard

Real-time overview of 6 active API projects, 14 registered contracts, 3 breaking changes caught before merging, and a 94.2% CI validation pass rate across 187 automated test runs — all rendered from the live SQLite-backed API.

![Governance Dashboard](docs/screenshots/02-dashboard.png)

### 3. Projects

All active API project workspaces listed with contract counts and creation timestamps — Payment Gateway API, User Identity Service, Inventory Management, Order Fulfilment API, Analytics Pipeline, and Notification Hub.

![Projects](docs/screenshots/03-projects.png)

### 4. Contracts

Version-controlled OpenAPI contract registry showing each contract's project association, version tag, status (active/deprecated), and breaking change count — the audit trail for every spec revision.

![Contracts](docs/screenshots/04-contracts.png)

### 5. Visual Diff / Compare

The semantic diff tool for comparing two OpenAPI specifications side-by-side — detecting parameter changes, schema modifications, and breaking endpoint removals before they reach production.

![Visual Diff / Compare](docs/screenshots/05-compare.png)

---

## Key Features

- **Semantic OpenAPI Diff Engine**: Detects endpoint removals, method removals, required parameter additions, schema type changes, narrowed enums, and response property removals across OpenAPI 3.0.x and 3.1.x.
- **Interactive Visual Diff Explorer**: Web UI to inspect contract changes with severity filters, compatibility tags, JSON Pointer locations, and remediation recommendations.
- **Quality & Governance Dashboard**: Overview of registered contracts, breaking changes detected, and CI pass rates.
- **Standalone CLI (`acs`)**: Zero-server local contract validation and diffing with deterministic exit codes (`0`, `1`, `2`, `3`).
- **Live Contract Testing**: Verifies real service responses against OpenAPI schemas with strict SSRF defense.
- **Immutable Contract Revisioning**: Prevents silent history overwrites; restores create audited new revisions.
- **CI/CD Integration**: Pre-configured GitHub Actions workflow for pull-request gating with Markdown step summaries.

---

## Screenshots

### 1. Visual Contract Diff & Breaking Change Analyzer
Inspect semantic differences, breaking changes, and remediation suggestions:
![Visual Contract Diff](docs/assets/visual-diff.png)

### 2. Quality & Governance Dashboard
Track API contracts, CI pass rates, and blocked regressions:
![Quality Dashboard](docs/assets/dashboard.png)

### 3. Live Contract Testing Engine
Execute real HTTP tests against targets with automated schema validation and SSRF guards:
![Live Testing](docs/assets/live-testing.png)

### 4. API Project & Workspace Management
Organize services, environments, and contract revisions:
![Projects Workspace](docs/assets/projects.png)

---

## Quick Start (CLI)

### 1. Installation



# Create virtual environment and install CLI
uv venv --python 3.12 .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uv pip install -e ".[api,dev]"
```

### 2. Validate an OpenAPI Specification

```bash
acs validate contracts/examples/baseline_petstore.yaml
```

### 3. Run Semantic Contract Diff

```bash
acs diff contracts/examples/baseline_petstore.yaml contracts/examples/candidate_breaking.yaml
```

Output:
```text
API Contract Studio Diff: FAILED
Baseline:  Petstore Service (1.0.0)
Candidate: Petstore Service (2.0.0)

Changes:   Total=5 | Breaking=5 | Potentially Breaking=0 | Non-Breaking=0
Severity:  Critical=2 | High=3 | Medium=0 | Low=0

Findings:
  🚨 [CRITICAL] ACS-PATH-REMOVED at #/paths//pets/{petId} [FAILS CI]
     Message:     Path '/pets/{petId}' was removed from the API.
     Remediation: Restore path '/pets/{petId}' or deprecate it before removal.
  🚨 [HIGH] ACS-REQ-PARAM-ADDED-REQUIRED at #/paths//pets/get/parameters/tenant_id [FAILS CI]
     Message:     New required parameter 'tenant_id' added to GET /pets.
     Remediation: Make parameter 'tenant_id' optional with a sensible default value.
```

---

## Web Platform & Local Development

### Starting Backend & Frontend

```bash
# 1. Apply database migrations
uv run alembic upgrade head

# 2. Start FastAPI Backend (Port 8000)
uv run uvicorn apps.api.app.main:app --reload --port 8000

# 3. In another terminal, start Next.js Frontend (Port 3000)
cd apps/web
npm install --ignore-scripts
npm run dev
```

Visit `http://localhost:3000` to access the interactive web interface.

### Docker Compose

```bash
docker compose up -d
```

---

## Testing

```bash
# Run all unit, integration, and security tests (34 tests)
uv run pytest -v

# Run frontend production build
cd apps/web && npm run build
```

---

## Architecture

See [docs/architecture.md](docs/architecture.md) for details on design and data flow.
See [docs/breaking-change-rules.md](docs/breaking-change-rules.md) for the catalog of implemented compatibility rules.
See [docs/cli.md](docs/cli.md) for the complete CLI manual.
See [docs/ci-cd.md](docs/ci-cd.md) for GitHub Actions integration.
See [docs/security.md](docs/security.md) for SSRF defense and credential handling.

---

## License

[Apache-2.0](LICENSE) © API Contract Studio Contributors.
