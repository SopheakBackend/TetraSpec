#!/usr/bin/env python3
"""
TetraSpec Presenter & Dashboard Engine
Implements /tetraspec-status, /tetraspec-dashboard, and /tetraspec-present.
Summarizes workspace health, projects in Backend/ and Frontend/, spec states, and task progress.
"""

import os
import sys
import json

def show_status(workspace_root=None, metadata_dir=None):
    if workspace_root is None:
        tetraspec_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        workspace_root = os.path.dirname(tetraspec_root)
    if metadata_dir is None:
        tetraspec_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        metadata_dir = os.path.join(tetraspec_root, "Legs")
    print("=== TetraSpec Workspace Status ===")
    
    all_projects = []
    for cat in ["Backend", "Frontend"]:
        cat_path = os.path.join(workspace_root, cat)
        if os.path.exists(cat_path):
            for p in os.listdir(cat_path):
                if os.path.isdir(os.path.join(cat_path, p)):
                    all_projects.append((p, cat))
                    
    print(f"Total Projects in Workspace: {len(all_projects)}")
    
    for p, cat in all_projects:
        spec_path = os.path.join(metadata_dir, f"spec-{p}.json")
        fw = "unknown"
        db = "unknown"
        auth = "unknown"
        if os.path.exists(spec_path):
            with open(spec_path, "r", encoding="utf-8") as f:
                spec = json.load(f)
                fw = spec.get("framework", "unknown")
                db = spec.get("database", "unknown")
                auth = spec.get("auth", "unknown")
        print(f"  - [{cat}] Project: {p} | Framework: {fw} | DB: {db} | Auth: {auth}")

if __name__ == "__main__":
    show_status()

