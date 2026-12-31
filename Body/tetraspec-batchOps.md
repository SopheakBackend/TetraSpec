# Instruction: /tetraspec-batchOps (Multi-Project Batch Operations)

When the user triggers `/tetraspec-batchOps`:
1. **Operation Selection**: Ask which batch operation to execute:
   - `scan-all`: Run scan routines across all active projects.
   - `test-all`: Execute test suites across all active projects.
   - `health-all`: Generate workspace health scoring report (`workspace-health.md`).
   - `push-all`: Push all modified projects to remote repositories.
2. **Scope Filter**: Ask whether to target `Backend/`, `Frontend/`, or `All` projects.
3. **Execution**: Loop through the matching projects and execute the selected operation.
4. **Consolidated Summary**: Present a clean markdown table summarizing success/failure and metrics for each project in chat.