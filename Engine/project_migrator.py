#!/usr/bin/env python3
"""
TetraSpec Project Migrator & Cloner
Clones existing projects to new names and updates internal metadata.
"""

import os
import sys
import shutil
import json

def clone_project(source_name, new_name, workspace_root=None, metadata_dir=None):
    if workspace_root is None:
        tetraspec_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        workspace_root = os.path.dirname(tetraspec_root)
    if metadata_dir is None:
        tetraspec_root = os.path.dirname(os.path.abspath(__file__))
        metadata_dir = os.path.join(os.path.dirname(tetraspec_root), "Legs")

    source_path = None
    source_cat = None
    for cat in ["Backend", "Frontend"]:
        p_dir = os.path.join(workspace_root, cat, source_name)
        if os.path.exists(p_dir):
            source_path = p_dir
            source_cat = cat
            break
            
    if not source_path:
        print(f"[-] Source project '{source_name}' not found.")
        return {"error": f"Source project '{source_name}' not found"}
        
    dest_path = os.path.join(workspace_root, source_cat, new_name)
    if os.path.exists(dest_path):
        print(f"[-] Destination project '{new_name}' already exists.")
        return {"error": f"Destination project '{new_name}' already exists"}
        
    print(f"[*] Cloning project '{source_name}' to '{new_name}' in {source_cat}/...")
    shutil.copytree(source_path, dest_path)
    
    # Copy spec and task log if present
    src_spec = os.path.join(metadata_dir, f"spec-{source_name}.json")
    dest_spec = os.path.join(metadata_dir, f"spec-{new_name}.json")
    if os.path.exists(src_spec):
        with open(src_spec, "r", encoding="utf-8") as f:
            spec = json.load(f)
        spec["project_name"] = new_name
        spec["project_path"] = dest_path
        with open(dest_spec, "w", encoding="utf-8") as f:
            json.dump(spec, f, indent=2)
            
    src_task = os.path.join(metadata_dir, f"task-{source_name}.md")
    dest_task = os.path.join(metadata_dir, f"task-{new_name}.md")
    if os.path.exists(src_task):
        with open(src_task, "r", encoding="utf-8") as f:
            task_content = f.read()
        task_content = task_content.replace(source_name, new_name)
        with open(dest_task, "w", encoding="utf-8") as f:
            f.write(task_content)
            
    print(f"[+] Successfully cloned project to '{new_name}'!")
    return {"status": "success", "source": source_name, "destination": new_name, "path": dest_path}

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "test_django_app"
    dst = sys.argv[2] if len(sys.argv) > 2 else "test_django_app_clone"
    print(json.dumps(clone_project(src, dst), indent=2))
