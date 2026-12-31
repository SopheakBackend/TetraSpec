# Instruction: /tetraspec-gitIssue (GitHub Issue Automation)

When the user triggers `/tetraspec-gitIssue`:
1. **Target Selection**: Ask which project (`Backend/<project_name>` or `Frontend/<project_name>`) and what type of issue to open (bug / feature / task / security).
2. **Metadata Gathering**: Read project specifications (`Legs/spec-XXX.json`) and active task logs (`Legs/task-XXX.md`) via MCP resources (`tetraspec://metadata/<project_name>`).
3. **Issue Formulation**: Draft an informative issue title and body summarizing the problem, current state, and acceptance criteria.
4. **GitHub Issue Creation**: Use GitHub MCP tool calls to open the issue on the remote repository.
5. **Confirmation**: Present the created GitHub issue URL in chat.