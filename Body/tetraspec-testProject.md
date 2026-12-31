# Instruction: /tetraspec-testProject (Automated Test Execution)

When the user triggers `/tetraspec-testProject`:
1. **Target Selection**: Ask which project to test (`Backend/<project_name>` or `Frontend/<project_name>`).
2. **Framework Detection**: Read `Legs/spec-XXX.json` to identify the framework and test runner convention (e.g., `pytest` for Django, `npm test` for React/Node, `dotnet test` for ASP.NET).
3. **Execution**: Run the native test command inside the project directory.
4. **Report Generation**: Save the test results and console output to `Legs/test-report-<project_name>.md`.
5. **Summary Presentation**: Output a clean pass/fail summary in chat.