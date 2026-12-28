# Instruction: /tetraspec-status (Project Status Check)

When the user triggers `/tetraspec-status`:
1. **Run Presenter Engine**: Execute `python Engine/presenter.py` to scan `Backend/` or `Frontend/` for active projects, read project specs from `TetraSpec/Legs/`, database configs, auth strategies, and active states.
2. **Display Workspace Summary**: Output a clean console/chat summary of active projects, framework types, database engines, and authentication configurations.
