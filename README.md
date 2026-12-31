# TetraSpec Framework
# Note : this is the first iteration, it will gets more update as more Dev using it.
TetraSpec is an advanced AI development framework designed for VS Code agents. It establishes a structured, robust engineering methodology for greenfield scaffolding and brownfield evolution across diverse backend and frontend technology stacks.

---

## Workspace Layout

```text
Workspace Root/
├── Backend/             ← User backend projects (Django, ASP.NET, Laravel, Node.js, Spring Boot)
├── Frontend/            ← User frontend projects (React, Vue, Next.js, Angular)
└── TetraSpec/
    ├── Head/SKILL.md                    ← Master rules and agent constraints
    ├── Body/tetraspec-*.md              ← 15 slash command instruction files
    ├── Engine/*.py                      ← Python execution engines
    ├── MCP/                             ← Model Context Protocol (MCP) server layer
    └── Legs/                            ← Execution metadata only (specs, tasks, scans, archives)
```

---

## Architecture: Head / Body / Engine / MCP / Legs

- **Head (Brain):** Contains global house rules, agent personas, and core engineering constraints (`Head/SKILL.md`).
- **Body (Instructions):** Contains 15 structured instruction files (`tetraspec-*.md`) defining exact execution steps for each slash command.
- **Engine (Execution):** Contains Python scripts (`Engine/*.py`) that handle deterministic scaffolding, scanning, configuration changes, archiving, and presentation.
- **MCP (Protocol Layer - Experimental / Test State):** Contains the custom TetraSpec MCP server (`MCP/tetraspec_server.py`) and configuration (`mcp.json`). This layer is currently in an experimental / test state to evaluate native agent resource queries and GitHub cloud integration.
- **Backend / Frontend (User Code):** Isolated at the workspace root to keep project code cleanly separated from framework logic.
- **Legs (Metadata):** Stores runtime execution metadata including specification JSONs, task tracking logs, scan reports, and project archives.

---

## Complete Slash Command Directory (15 Commands)

### Stage 1: Green Field Creation
1. `/tetraspec-newProject` - Interactive wizard: asks domain, framework, project name, scouts custom frameworks, and scaffolds canonical base structure in `Backend/` or `Frontend/`.

### Stage 2: Brown Field Scan and Evolve
2. `/tetraspec-scanProject` - Read-only scan of existing projects in `Backend/` or `Frontend/`, detecting framework, version, database configuration, structure, and drift from original specs.
3. `/tetraspec-updateProject` - Grilling enabled. Modifies or fixes existing projects, collecting context before compiling impact analysis.
4. `/tetraspec-addFeature` - Grilling enabled. Adds new features or modules with targeted context capture and dependency mapping.

### Stage 3: Task Decomposition and Execution
5. `/tetraspec-breakTasks` - Decomposes source-of-truth files into sequential subtasks with checkbox formatting in task logs.
6. `/tetraspec-executeTask` - Granular execution: reads active task logs, executes exactly one unchecked subtask, marks it complete, and stops to prevent token burn and agent laziness.

### Stage 4: Configuration Tweaks
7. `/tetraspec-changeDatabase` - Swaps database engines (PostgreSQL, MySQL, SQLite, SQL Server) with impact disclosure. (experimental)
8. `/tetraspec-toggleAuth` - Adds authentication strategies (JWT, Session, OAuth) on demand. (experimental)

### Stage 5: Presentation, Utilities, and Cloud Pipeline
9. `/tetraspec-archiveProject` - Captures full current state into an appendable archive for cross-agent handover and continuity.
10. `/tetraspec-pushToGitHub` - Pushes project code and metadata to GitHub via GitHub MCP tool calls, creating branches, commits, and Pull Requests.
11. `/tetraspec-gitIssue` - Creates GitHub issues on remote repositories using project metadata from `TetraSpec/Legs/`.
12. `/tetraspec-batchOps` - Executes batch operations across multiple projects in the workspace.
13. `/tetraspec-testProject` - Executes framework-native test suites and generates test reports in `TetraSpec/Legs/`.
14. `/tetraspec-present` - Generates standalone HTML/SVG architecture and workflow diagrams.
15. `/tetraspec-dashboard` - Scaffolds admin and monitoring UI views following dashboard design guidelines.
16. `/tetraspec-status` - Provides a read-only summary of active projects, frameworks, databases, authentication, and task progress.
17. `/tetraspec-help` - Displays the command directory in chat.

---

## Key Framework Rules

- **Anti-Shortcut Rule:** No single-file framework structures or mock placeholders. Canonical, production-ready base layouts are mandatory.
- **Single-Task Execution:** Agents execute strictly one subtask per invocation of `/tetraspec-executeTask`.
- **Grilling Layer:** Mandatory 2-8 targeted context questions before source-of-truth generation for feature additions and updates.
- **Dynamic Path Resolution:** Python engines automatically resolve paths relative to `os.getcwd()` and `__file__`.

---

## Python Execution Engines

- `scaffolder.py`: Generates canonical base structures in `Backend/` or `Frontend/` and initializes metadata in `TetraSpec/Legs/`.
- `scanner.py`: Performs read-only scans and drift detection against project specifications.
- `presenter.py`: Summarizes workspace health, project states, and task progress.
- `config_engine.py`: Manages database swaps and authentication toggles.
- `archiver.py`: Compiles session history and handover notes into project archives.
- `source_of_truth.py`: Compiles grilling answers and impact analysis into feature/update specs.
- `task_breaker.py`: Decomposes specs into checklist task logs.
- `task_executor.py`: Manages single-task execution and checkbox completion.
- `health_engine.py`: Aggregates cross-project health metrics and dashboards.
- `secret_manager.py`: Manages per-project `.env` configurations.
- `project_migrator.py`: Handles project cloning and migration.

---

## Verification and Testing

To verify workspace health and project scanning from the workspace root:

```bash
python Engine/presenter.py
python Engine/scanner.py test_django_app
python Engine/health_engine.py
```
