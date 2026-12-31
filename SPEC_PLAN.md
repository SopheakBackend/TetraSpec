# TetraSpec — Master Specification Plan & Completion Record (Part 1)

**Status:** Fully Implemented & Verified  
**Location:** `d:\TetraSpec\SPEC_PLAN.md`  
**Purpose:** Comprehensive single source of truth for all architecture rules, slash commands, grilling logic, dependency mappings, and completion status. Designed for future agent context restoration.

---

## 1. Executive Summary & Completion Status

The **TetraSpec** application development framework has been fully designed and scaffolded in `d:\TetraSpec`. All master rules (`Head/SKILL.md`), engine instructions (`Body/tetraspec-*.md`), and execution specifications (`Legs/`) are in place.

### Implemented File Inventory
- **Head / Brain:**
  - `d:\TetraSpec\Head\SKILL.md` (Master rules, anti-shortcut, grilling, single-task execution, dependency policies)
- **Body / Engine (13 Slash Commands):**
  - `d:\TetraSpec\Body\tetraspec-newProject.md`
  - `d:\TetraSpec\Body\tetraspec-scanProject.md`
  - `d:\TetraSpec\Body\tetraspec-updateProject.md`
  - `d:\TetraSpec\Body\tetraspec-addFeature.md`
  - `d:\TetraSpec\Body\tetraspec-breakTasks.md`
  - `d:\TetraSpec\Body\tetraspec-executeTask.md`
  - `d:\TetraSpec\Body\tetraspec-archiveProject.md`
  - `d:\TetraSpec\Body\tetraspec-changeDatabase.md`
  - `d:\TetraSpec\Body\tetraspec-toggleAuth.md`
  - `d:\TetraSpec\Body\tetraspec-present.md`
  - `d:\TetraSpec\Body\tetraspec-dashboard.md`
  - `d:\TetraSpec\Body\tetraspec-status.md`
  - `d:\TetraSpec\Body\tetraspec-help.md`

---

## 2. Architecture: Head / Body / Legs

| Folder | Role | Description |
|--------|------|-------------|
| **Head** | Brain | `SKILL.md` containing global house rules, agent persona, and core constraints. |
| **Body** | Engine | Individual slash command instruction files (`tetraspec-*.md`) defining exact execution steps. |
| **Backend** | Code | User backend project code (Django, ASP.NET, Laravel, Node.js, Spring Boot). |
| **Frontend** | Code | User frontend project code (React, Vue, Next.js, Angular). |
| **Legs** | Metadata | Runtime workspace holding only execution metadata (spec JSONs, task logs, scan reports, feature specs, config records, archives). |

**Rule:** User project code resides in `Backend/`/`Frontend/`. All metadata, specs, task logs, and execution files must reside in `TetraSpec/Legs/` (or `Legs/`) to keep project roots clean.

---

## 3. Command Naming Convention

- **Prefix:** `/tetraspec-`
- **Format:** lowerCamelCase (no hyphens inside the command name)
- **Example:** `/tetraspec-addFeature`, `/tetraspec-executeTask`

---

## 4. Complete Slash Command Directory (13 Commands)

### Stage 1: Green Field — Creation (SpecKit)
1. **`/tetraspec-newProject`** — Interactive wizard: asks domain, framework (Django, ASP.NET, Laravel, Node.js, Spring Boot, React, Vue, Next.js, Angular), project name (free text), scouts custom frameworks, scaffolds canonical base structure in `Backend/` or `Frontend/`.

### Stage 2: Brown Field — Scan & Evolve (OpenSpec + Skills)
2. **`/tetraspec-scanProject`** — Read-only scan of existing project in `Backend/` or `Frontend/`. Reports structure, framework, version, database, and drift from original spec (`spec-XXX.json` in `TetraSpec/Legs/`).
3. **`/tetraspec-updateProject`** — **Grilling enabled.** Modifies or fixes existing project. Grills user (2–8 questions), creates source-of-truth file with impact analysis before coding.
4. **`/tetraspec-addFeature`** — **Grilling enabled.** Adds new module/feature. Grills user with context questions + Custom Context, compiles source-of-truth file with impact analysis and dependencies.

### Stage 3: Task Decomposition & Execution
5. **`/tetraspec-breakTasks`** — Decomposes source-of-truth file into sequential subtasks with `[ ]` checkboxes in `Legs/task-XXX.md`.
6. **`/tetraspec-executeTask`** — Granular execution: reads active `task-XXX.md`, executes **only one** unchecked subtask, marks it `[x]`, then stops. Prevents token burn and agent laziness.

### Stage 4: Configuration (Post-Creation Tweaks)
7. **`/tetraspec-changeDatabase`** — Swaps default SQLite to PostgreSQL, MySQL, etc.
8. **`/tetraspec-toggleAuth`** — Adds authentication on demand (left out of base scaffold).

### Stage 5: Presentation & Utilities (Optional Skills)
17. **`/tetraspec-batchOps`** — Executes batch operations across multiple workspace projects.
15. **`/tetraspec-gitIssue`** — Creates GitHub issues on remote repositories using project metadata from `Legs/`.
16. **`/tetraspec-testProject`** — Executes framework-native test suites and generates test reports in `Legs/`.
14. **`/tetraspec-pushToGitHub`** — Pushes project code and metadata to GitHub via GitHub MCP tool calls, creating branches, commits, and Pull Requests.
9. **`/tetraspec-archiveProject`** — Captures full current state into appendable archive (`Legs/project-archive.md`) for cross-agent continuity.
10. **`/tetraspec-present`** — Archify generates HTML/SVG architecture diagram (`diagram-XXX.html`).
11. **`/tetraspec-dashboard`** — Dashboard-design skill scaffolds admin/monitoring UI (`dashboard-XXX/`).
12. **`/tetraspec-status`** — Read-only summary of active project, framework, version, database, and task progress.
13. **`/tetraspec-help`** — Displays command directory in chat.

---

## 5. The Grilling Layer (Context Capture)
Mandatory before source-of-truth generation for `addFeature` and `updateProject`.
- **Question Count:** 2–7 questions based on complexity (hard cap 8).
- **Starters:** Primary goal, auth level/users, success criteria.
- **Escape Hatches:** `/skip`, `/done`, and Custom Context free-text field.

---

## 6. Source-of-Truth & Impact Analysis Structure
Output in `Legs/` before coding: User request, Grilling Q&A, Custom Context, Acceptance criteria, Affected Code (create/modify/delete), Affected Modules, New Dependencies Required (with target dependency file), and Risk Assessment.

---

## 7. Framework → Dependency File Map
- **Django:** `requirements.txt`
- **ASP.NET:** `*.csproj`
- **Laravel:** `composer.json`
- **Node.js:** `package.json`
- **Spring Boot:** `pom.xml` / `build.gradle`

---

## 8. Key Technical Decisions & Master Rules (`Head/SKILL.md`)
- **Default Database:** SQLite
- **Authentication:** Opt-in via `/tetraspec-toggleAuth`
- **Framework Versions:** Latest stable
- **Anti-Shortcut Rule:** No single-file framework structures (canonical layout mandatory)
- **Single-Task Execution:** One subtask per `/tetraspec-executeTask` call
- **Folder Boundary:** Head thinks, Body instructs, Legs executes
- **Memory & Continuity:** `project-archive.md` records session history
---

## 9. Future Roadmap: Model Context Protocol (MCP) Integration (Version 2)
**Status:** Planned / Optional Extension
**Purpose:** Supercharge TetraSpec with native Model Context Protocol (MCP) support for advanced VS Code and Claude Desktop agents.

### Planned MCP Architecture
- **New Folder:** `TetraSpec/MCP/` containing `tetraspec_server.py` built using the Python MCP SDK.
- **Root Config:** `mcp.json` or `.vscode/mcp.json` to spin up the server daemon automatically.
- **Exposed Resources:**
  - `tetraspec://projects` (active workspace projects)
  - `tetraspec://spec/{project_name}` (structured project specs)
  - `tetraspec://tasks/{project_name}` (active task checklists)
- **Exposed Tools:** Native tool bindings for `scaffold_project`, `scan_project`, `complete_task`, etc.
- **GitHub MCP Integration (Cloud Pipeline):**
  - Integrate official GitHub MCP server tools for automated git branching, committing, pushing, and Pull Request creation.
  - Enable autonomous end-to-end cloud development pipelines where AI agents scaffold, build, test, and push code directly to GitHub via MCP tool calls.
- **Backward Compatibility:** Designed as an optional enhancement layer; core CLI/script execution via `Engine/` remains fully functional whether MCP is active or not.

