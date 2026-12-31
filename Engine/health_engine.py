#!/usr/bin/env python3
"""
TetraSpec Cross-Project Health Engine
Scans workspace projects, aggregates test reports, scan reports, and git status,
and generates workspace health metrics and matrix in Legs/.
"""

import os
import sys
import json
from datetime import datetime

def generate_health_report(workspace_root=None, metadata_dir=None):
    if workspace_root is None:
        tetraspec_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        workspace_root = os.path.dirname(tetraspec_root)
    if metadata_dir is None:
        tetraspec_root = os.path.dirname(os.path.abspath(__file__))
        metadata_dir = os.path.join(os.path.dirname(tetraspec_root), "Legs")

    print("[*] Generating workspace health report...")
    
    projects_health = []
    
    for cat in ["Backend", "Frontend"]:
        cat_path = os.path.join(workspace_root, cat)
        if os.path.exists(cat_path):
            for p in os.listdir(cat_path):
                p_dir = os.path.join(cat_path, p)
                if os.path.isdir(p_dir):
                    spec_path = os.path.join(metadata_dir, f"spec-{p}.json")
                    scan_path = os.path.join(metadata_dir, f"scan-report-{p}.md")
                    test_path = os.path.join(metadata_dir, f"test-report-{p}.md")
                    
                    fw = "unknown"
                    db = "unknown"
                    auth = "unknown"
                    if os.path.exists(spec_path):
                        with open(spec_path, "r", encoding="utf-8") as f:
                            spec = json.load(f)
                            fw = spec.get("framework", "unknown")
                            db = spec.get("database", "unknown")
                            auth = spec.get("auth", "unknown")
                    
                    has_scan = os.path.exists(scan_path)
                    has_test = os.path.exists(test_path)
                    is_git = os.path.exists(os.path.join(p_dir, ".git"))
                    
                    # Basic scoring
                    score = 100
                    if not has_scan:
                        score -= 20
                    if not has_test:
                        score -= 20
                    if not is_git:
                        score -= 10
                        
                    projects_health.append({
                        "project_name": p,
                        "category": cat,
                        "framework": fw,
                        "database": db,
                        "auth": auth,
                        "has_spec": os.path.exists(spec_path),
                        "has_scan_report": has_scan,
                        "has_test_report": has_test,
                        "git_initialized": is_git,
                        "health_score": max(0, score)
                    })

    health_data = {
        "generated_at": datetime.now().isoformat(),
        "total_projects": len(projects_health),
        "projects": projects_health
    }
    
    os.makedirs(metadata_dir, exist_ok=True)
    json_path = os.path.join(metadata_dir, "workspace-health.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(health_data, f, indent=2)
        
    md_content = f"""# Workspace Health Dashboard
Generated: {health_data['generated_at']}
Total Projects: {health_data['total_projects']}

## Project Health Matrix

| Project | Category | Framework | Database | Auth | Git | Health Score |
|---|---|---|---|---|---|---|
"""
    for ph in projects_health:
        md_content += f"| {ph['project_name']} | {ph['category']} | {ph['framework']} | {ph['database']} | {ph['auth']} | {'Yes' if ph['git_initialized'] else 'No'} | {ph['health_score']}/100 |\n"

    md_content += "\n## Recommendations\n"
    for ph in projects_health:
        if ph['health_score'] < 100:
            md_content += f"- **{ph['project_name']}**: Score {ph['health_score']}/100. Consider running `/tetraspec-scanProject` or `/tetraspec-testProject`.\n"
        else:
            md_content += f"- **{ph['project_name']}**: Excellent health status (100/100).\n"

    md_path = os.path.join(metadata_dir, "workspace-health.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write(md_content)
        
    print(f"    [+] Generated Health Report: TetraSpec/Legs/workspace-health.json & md")
    return health_data

if __name__ == "__main__":
    generate_health_report()
