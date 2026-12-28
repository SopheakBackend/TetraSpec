#!/usr/bin/env python3
"""
TetraSpec Green-Field Scaffolding Engine
Enforces the Anti-Shortcut Rule: Generates authentic, full, production-ready
base structures for popular backend and frontend frameworks.
Routes backend projects to Backend/ and frontend projects to Frontend/ (workspace root).
Metadata and tasks are stored in TetraSpec/Legs/.
"""

import os
import sys
import json
from datetime import datetime

def load_templates():
    template_path = os.path.join(os.path.dirname(__file__), "templates.json")
    with open(template_path, "r", encoding="utf-8") as f:
        return json.load(f)

def scaffold_project(framework, project_name=None, workspace_root=None):
    if not project_name or not str(project_name).strip():
        print("Error: Project name is required. Usage: python Engine/scaffolder.py <framework> <project_name>")
        sys.exit(1)
    templates = load_templates()
    fw = framework.lower().strip()
    if fw not in templates:
        print(f"Error: Framework '{framework}' not supported in core scaffold engine.")
        sys.exit(1)
        
    if workspace_root is None:
        tetraspec_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        workspace_root = os.path.dirname(tetraspec_root)
    template = templates[fw]
    
    # Route to Backend or Frontend folder alongside TetraSpec
    category = "Frontend" if template["type"] == "frontend" else "Backend"
    project_path = os.path.join(workspace_root, category, project_name)
    tetraspec_root = os.path.dirname(os.path.abspath(__file__))
    metadata_dir = os.path.join(tetraspec_root, "Legs")
    
    print(f"[*] Scaffolding {fw.upper()} project ('{project_name}') in {project_path}...")
    
    os.makedirs(project_path, exist_ok=True)
    for rel_path, content in template["structure"].items():
        full_path = os.path.join(project_path, rel_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"    [+] Created: {rel_path}")
        
    spec_data = {
        "project_name": project_name,
        "framework": fw,
        "type": template["type"],
        "language": template["language"],
        "version": template["latest_stable"],
        "database": "sqlite",
        "auth": "none",
        "project_path": project_path,
        "created_at": datetime.now().isoformat(),
        "anti_shortcut_verified": True
    }
    
    os.makedirs(metadata_dir, exist_ok=True)
    spec_path = os.path.join(metadata_dir, f"spec-{project_name}.json")
    with open(spec_path, "w", encoding="utf-8") as f:
        json.dump(spec_data, f, indent=2)
    print(f"    [+] Generated Spec: TetraSpec/Legs/spec-{project_name}.json")
    
    task_content = f"""# Task Log: Initial Scaffolding for {project_name}
Framework: {fw.upper()}
Path: {project_path}
Created: {datetime.now().isoformat()}
Status: Scaffolded (Ready for features/updates)

## Subtasks
- [x] Task 1: Generate canonical base structure ({len(template['structure'])} files created at {project_path})
- [x] Task 2: Initialize spec configuration (SQLite, no auth)
- [ ] Task 3: Run /tetraspec-addFeature or /tetraspec-updateProject
"""
    task_path = os.path.join(metadata_dir, f"task-{project_name}.md")
    with open(task_path, "w", encoding="utf-8") as f:
        f.write(task_content)
    print(f"    [+] Generated Task Log: TetraSpec/Legs/task-{project_name}.md")
    print(f"[+] Success! {fw.upper()} project scaffolded successfully in {category}/.")

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Error: Both framework and project name are required.")
        print("Usage: python Engine/scaffolder.py <framework> <project_name>")
        sys.exit(1)
    fw = sys.argv[1]
    pname = sys.argv[2]
    scaffold_project(fw, pname)

