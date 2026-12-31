# Instruction: /tetraspec-archiveProject (Context & Memory Archive)

When the user triggers `/tetraspec-archiveProject`:
1. **Gather Artifacts**: Locate all generated artifacts in `Legs/` for the target project (spec JSON, scan reports, feature specs, config changes, task logs).
2. **Compile Archive**: Run `python Engine/archiver.py <project_name>` to compile session history and handover notes into `Legs/project-archive.md`.
3. **Present Summary**: Display the generated archive summary to confirm successful handover state capture for future agents.
3. **Optional Cloud Push (GitHub MCP)**: If the GitHub MCP server is active, use GitHub MCP tool calls to commit the updated `TetraSpec/Legs/project-archive.md` and push the handover branch to your remote repository.
