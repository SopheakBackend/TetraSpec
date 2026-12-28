# Instruction: /tetraspec-scanProject (Brown Field Scan)

When the user triggers `/tetraspec-scanProject`:
1. **Scan the active project** in `Backend/` or `Frontend/` (workspace root), locating it via its spec in `TetraSpec/Legs/`.
2. **Detect framework, version, database configuration, structure, and any drift** from the original spec (`spec-XXX.json` in `TetraSpec/Legs/`).
3. **Generate a human-readable scan report** in `TetraSpec/Legs/scan-report-XXX.md`.
4. **Present summary of findings** in chat.
