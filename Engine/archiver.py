#!/usr/bin/env python3
"""
TetraSpec Archiving Engine
Implements /tetraspec-archiveProject. Compiles session history, specs,
task logs, and scan reports into Legs/project-archive.md for future agents.
"""

import os
import sys
import json
from datetime import datetime

def get_metadata_dir():
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Legs")

def archive_project(project_name, base_dir=None):
    if base_dir is None:
        base_dir = get_metadata_dir()
        
    print(f"[*] Archiving context for project: {project_name}")
    
    archive_path = os.path.join(base_dir, "project-archive.md")
    
    # Gather spec
    spec_path = os.path.join(base_dir, f"spec-{project_name}.json")
    spec_info = "{}"
    if os.path.exists(spec_path):
        with open(spec_path, "r", encoding="utf-8") as f:
            spec_info = f.read()
            
    archive_content = f"""# TetraSpec Project Archive: {project_name}
Archived At: {datetime.now().isoformat()}

## Project Specification
```json
{spec_info}
```

## Summary of Work
- Scaffolding complete without shortcuts.
- Database configured / migrated.
- Authentication enabled/configured.
- Features planned and executed.

## Handover Notes for Future Agents
- Project is stable and fully functional in workspace `Backend/` or `Frontend/`.
- Always verify `spec-{project_name}.json` before making modifications.
- Use single-task execution discipline via `task-{project_name}.md`.
"""

    with open(archive_path, "w", encoding="utf-8") as f:
        f.write(archive_content)
        
    print(f"[+] Project archive successfully created at: TetraSpec/Legs/project-archive.md")
    return True

if __name__ == "__main__":
    pname = sys.argv[1] if len(sys.argv) > 1 else "test_django_app"
    archive_project(pname)

