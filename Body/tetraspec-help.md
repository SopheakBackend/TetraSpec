# Instruction: /tetraspec-help (Command Directory)

When the user triggers `/tetraspec-help`:
1. **Display Command Directory**: Present a formatted list of all TetraSpec slash commands along with their precise meanings and usage:

### Stage 1: Green Field Creation
- `/tetraspec-newProject` - Interactive wizard that asks for domain, framework, and project name, scouts custom frameworks, and scaffolds a canonical, production-ready base structure in `Backend/` or `Frontend/`.

### Stage 2: Brown Field Scan & Evolve
- `/tetraspec-scanProject` - Performs a read-only scan of existing projects in `Backend/` or `Frontend/`, detecting framework, version, database configuration, structure, and drift from the original spec.
- `/tetraspec-updateProject` - Grilling-enabled update command that asks 2-8 targeted questions to modify or fix existing projects before compiling an impact analysis source-of-truth.
- `/tetraspec-addFeature` - Grilling-enabled feature addition command that captures feature requirements and custom context to compile an impact analysis and dependency mapping.

### Stage 3: Task Decomposition & Execution
- `/tetraspec-breakTasks` - Decomposes a source-of-truth specification file into sequential subtasks with checkbox formatting in a task log (`TetraSpec/Legs/task-XXX.md`).
- `/tetraspec-executeTask` - Granular execution engine that reads the active task log, executes strictly one unchecked subtask, marks it complete (`[x]`), and stops to prevent token burn and agent laziness.

### Stage 4: Configuration Tweaks
- `/tetraspec-changeDatabase` - Swaps database engines (PostgreSQL, MySQL, SQLite, SQL Server) with impact disclosure and driver dependency mapping.
- `/tetraspec-toggleAuth` - Adds authentication strategies (JWT, Session, OAuth/Social) on demand with required routing and package adjustments.

### Stage 5: Presentation & Utilities
- `/tetraspec-archiveProject` - Captures the full current workspace state into an appendable archive (`TetraSpec/Legs/project-archive.md`) for cross-agent handover and continuity.
- `/tetraspec-pushToGitHub` - Pushes project code and metadata to GitHub via GitHub MCP tool calls, creating branches, commits, and Pull Requests.
- `/tetraspec-gitIssue` - Creates GitHub issues on remote repositories using project metadata from `TetraSpec/Legs/`.
- `/tetraspec-batchOps` - Executes batch operations (scan all, test all, health check, push all) across multiple projects in the workspace.
- `/tetraspec-testProject` - Executes framework-native test suites and generates test reports in `TetraSpec/Legs/`.
- `/tetraspec-present` - Runs Archify to generate standalone HTML/SVG architecture and workflow diagrams (`TetraSpec/Legs/diagram-XXX.html`).
- `/tetraspec-dashboard` - Scaffolds admin and monitoring UI views following dashboard design guidelines (`TetraSpec/Legs/dashboard-XXX/`).
- `/tetraspec-status` - Read-only summary of active projects, framework types, database engines, authentication configurations, and task progress.
- `/tetraspec-help` - Displays this complete command directory in chat.
