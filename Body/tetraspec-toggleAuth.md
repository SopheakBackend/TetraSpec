# Instruction: /tetraspec-toggleAuth (Authentication Add-on)

When the user triggers `/tetraspec-toggleAuth`:
1. **Context Grilling (2-8 Questions)**: Ask auth strategy (JWT, Session, OAuth/Social, None), user roles needed, and password reset flows. Support `/skip`, `/done`, and Custom Context.
2. **Impact Disclosure**: Run `python Engine/config_engine.py auth <project_name> <auth_strategy>` to generate `TetraSpec/Legs/config-change-auth-<project_name>.md` detailing affected routing/settings files, auth package dependencies, and risk assessment.
3. **User Approval**: Present source-of-truth for sign-off.
4. **Task Execution**: Break tasks via `python Engine/task_breaker.py` and execute one task at a time via `python Engine/task_executor.py`.
