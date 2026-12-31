# Instruction: /tetraspec-pushToGitHub (GitHub Cloud Pipeline)

When the user triggers `/tetraspec-pushToGitHub`:
1. **Target Selection**: Ask which project to push (`Backend/<project_name>` or `Frontend/<project_name>`).
2. **Readiness Check**: Use the `check_github_readiness` MCP tool to verify project files exist and check local git initialization.
3. **Git Initialization & Branching**: 
   - If `.git` does not exist, initialize a local git repository.
   - Create and checkout a feature branch (e.g., `feature/<project_name>-release`).
4. **Cloud Commit & Push**:
   - Stage all project files in `Backend/<project_name>/` or `Frontend/<project_name>/` along with metadata from `TetraSpec/Legs/`.
   - Commit changes with a descriptive summary message.
   - Push the branch to the remote GitHub repository using GitHub MCP tool calls.
5. **Pull Request Creation**:
   - Open a Pull Request on GitHub summarizing the project spec, task log, and archive notes.
   - Present the PR URL in chat upon success.
