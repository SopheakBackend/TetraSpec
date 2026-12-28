# Instruction: /tetraspec-breakTasks (Task Decomposition)

When the user triggers `/tetraspec-breakTasks`:
1. Locate the active source-of-truth file in `Legs/` (e.g., `feature-XXX.md` or `update-XXX.md`).
2. Read the acceptance criteria, affected files, and implementation details.
3. Decompose the work into sequential, manageable subtasks.
4. Write a task file to `Legs/task-XXX.md` formatted with checkbox subtasks (`- [ ] Task 1: ...`).
5. Present the task breakdown to the user and prompt them to start execution using `/tetraspec-executeTask`.
