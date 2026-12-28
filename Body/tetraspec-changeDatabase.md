# Instruction: /tetraspec-changeDatabase (Database Migration Configuration)

When the user triggers `/tetraspec-changeDatabase`:
1. **Context Grilling (2-8 Questions)**: Ask target database engine (PostgreSQL, MySQL, SQLite, SQL Server), migration intent, and connection parameters. Support `/skip`, `/done`, and Custom Context.
2. **Impact Disclosure**: Run `python Engine/config_engine.py db <project_name> <new_db>` to generate `TetraSpec/Legs/config-change-db-<project_name>.md` detailing affected files, driver dependencies, and risk assessment.
3. **User Approval**: Present source-of-truth for sign-off.
4. **Task Execution**: Break tasks via `python Engine/task_breaker.py` and execute one task at a time via `python Engine/task_executor.py`.
