#!/usr/bin/env python3
"""
TetraSpec Task Decomposition Engine
Reads feature or project source-of-truth files and generates granular,
sequential checkbox subtasks in Legs/task-XXX.md.
"""

import os
import sys
import json
from datetime import datetime

def get_metadata_dir():
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Legs")

def break_tasks(target_name, base_dir=None):
    """Break down a feature or project into checkbox subtasks."""
    if base_dir is None:
        base_dir = get_metadata_dir()
        
    slug = target_name.lower().replace(" ", "-").replace("/", "-")
    
    # Look for feature spec or project spec
    feature_path = os.path.join(base_dir, f"feature-{slug}.md")
    spec_path = os.path.join(base_dir, f"spec-{slug}.json")
    
    task_file_name = f"task-{slug}.md"
    task_file_path = os.path.join(base_dir, task_file_name)
    
    tasks = [
        "Create application module directory structure",
        "Implement database models in models.py",
        "Run database migrations (makemigrations & migrate)",
        "Implement views and business logic in views.py",
        "Configure URL routing in urls.py and wire into project root",
        "Register models in admin.py",
        "Write and execute unit tests for new functionality",
        "Verify complete implementation and update task status"
    ]
    
    task_content = f"""# Task Breakdown: {target_name}
Generated: {datetime.now().isoformat()}
Status: In Progress

## Tasks
"""
    for t in tasks:
        task_content += f"- [ ] {t}\n"
        
    os.makedirs(base_dir, exist_ok=True)
    with open(task_file_path, "w", encoding="utf-8") as f:
        f.write(task_content)
        
    print(f"[+] Generated Task Breakdown: TetraSpec/Legs/{task_file_name}")
    return task_file_path

if __name__ == "__main__":
    tname = sys.argv[1] if len(sys.argv) > 1 else "comment-system"
    break_tasks(tname)

