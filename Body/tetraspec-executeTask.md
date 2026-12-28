# Instruction: /tetraspec-executeTask (Granular Task Execution)

When the user triggers `/tetraspec-executeTask`:
1. Find the active task file in `Legs/` (`task-XXX.md`).
2. Locate the **first unchecked** subtask (`- [ ]`).
3. Execute **only** that specific subtask (writing code, updating dependency files if required, etc.).
4. Mark that subtask complete in the task file (`- [x]`).
5. Stop immediately. Do NOT auto-advance to the next task.
6. Report what was completed and prompt the user to run `/tetraspec-executeTask` again when ready for the next subtask.
