#!/usr/bin/env python3
"""
TetraSpec Secret & Environment Variable Manager
Manages .env templates and configuration secrets per project.
"""

import os
import sys
import json

def get_project_path(pname, workspace_root=None):
    if workspace_root is None:
        tetraspec_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        workspace_root = os.path.dirname(tetraspec_root)
    for cat in ["Backend", "Frontend"]:
        p_dir = os.path.join(workspace_root, cat, pname)
        if os.path.exists(p_dir):
            return p_dir
    return None

def manage_secrets(project_name, action="list", key=None, value=None, workspace_root=None):
    p_dir = get_project_path(project_name, workspace_root)
    if not p_dir:
        print(f"[-] Project '{project_name}' not found.")
        return {"error": f"Project '{project_name}' not found"}
        
    env_path = os.path.join(p_dir, ".env")
    example_path = os.path.join(p_dir, ".env.example")
    
    if action == "init":
        example_content = "# Environment variables for " + project_name + "\nPORT=8000\nDATABASE_URL=sqlite:///db.sqlite3\n"
        with open(example_path, "w", encoding="utf-8") as f:
            f.write(example_content)
        if not os.path.exists(env_path):
            with open(env_path, "w", encoding="utf-8") as f:
                f.write(example_content)
        print(f"[+] Initialized .env and .env.example for {project_name}")
        return {"status": "initialized", "project": project_name}
        
    elif action == "list":
        secrets = {}
        if os.path.exists(env_path):
            with open(env_path, "r", encoding="utf-8") as f:
                for line in f:
                    if "=" in line and not line.strip().startswith("#"):
                        k, v = line.strip().split("=", 1)
                        secrets[k] = "***" if "SECRET" in k or "TOKEN" in k or "PASSWORD" in k else v
        return {"project": project_name, "secrets": secrets}
        
    elif action == "set" and key and value:
        lines = []
        updated = False
        if os.path.exists(env_path):
            with open(env_path, "r", encoding="utf-8") as f:
                lines = f.readlines()
        
        new_lines = []
        for line in lines:
            if line.strip().startswith(key + "="):
                new_lines.append(f"{key}={value}\n")
                updated = True
            else:
                new_lines.append(line)
        if not updated:
            new_lines.append(f"{key}={value}\n")
            
        with open(env_path, "w", encoding="utf-8") as f:
            f.writelines(new_lines)
        print(f"[+] Updated secret '{key}' for {project_name}")
        return {"status": "updated", "key": key}

if __name__ == "__main__":
    pname = sys.argv[1] if len(sys.argv) > 1 else "test_django_app"
    act = sys.argv[2] if len(sys.argv) > 2 else "list"
    print(json.dumps(manage_secrets(pname, act), indent=2))
