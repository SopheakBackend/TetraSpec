#!/usr/bin/env python3
"""
TetraSpec Brown-Field Scanner Engine
Scans projects in Backend/ and Frontend/, detects framework/version/database,
compares against spec-XXX.json in TetraSpec/Legs/ for drift, and generates scan reports.
"""

import os
import sys
import json
from datetime import datetime

FRAMEWORK_SIGNATURES = {
    "django": {
        "files": ["manage.py", "myproject/settings.py"],
        "type": "backend",
        "language": "python"
    },
    "asp.net": {
        "files": ["Program.cs", "*.csproj"],
        "type": "backend",
        "language": "csharp"
    },
    "laravel": {
        "files": ["artisan", "composer.json"],
        "type": "backend",
        "language": "php"
    },
    "nodejs": {
        "files": ["package.json", "src/index.js"],
        "type": "backend",
        "language": "javascript"
    },
    "react": {
        "files": ["package.json", "src/App.tsx"],
        "type": "frontend",
        "language": "typescript"
    }
}

def detect_framework(project_path):
    """Detect framework by looking for signature files."""
    for fw, sig in FRAMEWORK_SIGNATURES.items():
        for sig_file in sig["files"]:
            if sig_file.endswith("*"):
                prefix = sig_file[:-1]
                for root, dirs, files in os.walk(project_path):
                    for f in files:
                        if f.startswith(prefix):
                            return fw
            else:
                if os.path.exists(os.path.join(project_path, sig_file)):
                    return fw
    return None

def find_project_path(project_name, workspace_root=None):
    if workspace_root is None:
        tetraspec_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        workspace_root = os.path.dirname(tetraspec_root)
    for cat in ["Backend", "Frontend"]:
        p_path = os.path.join(workspace_root, cat, project_name)
        if os.path.exists(p_path):
            return p_path
    return None

def scan_project(project_name=None, metadata_dir=None):
    if metadata_dir is None:
        tetraspec_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        metadata_dir = os.path.join(tetraspec_root, "Legs")
    """Scan a project and generate scan report."""
    if not project_name:
        # Find latest spec in Legs/
        specs = [f for f in os.listdir(metadata_dir) if f.startswith("spec-") and f.endswith(".json")]
        if not specs:
            print("No project specs found in Legs/")
            return
        specs.sort()
        latest_spec = specs[-1]
        project_name = latest_spec[5:-5] # strip spec- and .json

    project_path = find_project_path(project_name)
    if not project_path:
        print(f"[-] Project folder for '{project_name}' not found in Backend/ or Frontend/")
        return

    print(f"[*] Scanning project: {project_name} at {project_path}")

    detected_fw = detect_framework(project_path)

    spec_path = os.path.join(metadata_dir, f"spec-{project_name}.json")
    spec_data = None
    drift = False
    if os.path.exists(spec_path):
        with open(spec_path, "r", encoding="utf-8") as f:
            spec_data = json.load(f)
        if spec_data.get("framework") != detected_fw:
            drift = True

    file_count = 0
    dirs = []
    for root, dirs_, files in os.walk(project_path):
        for f in files:
            file_count += 1
        for d in dirs_:
            dirs.append(d)

    report = {
        "project_name": project_name,
        "project_path": project_path,
        "scan_date": datetime.now().isoformat(),
        "detected_framework": detected_fw,
        "spec_framework": spec_data.get("framework") if spec_data else None,
        "database": spec_data.get("database") if spec_data else "unknown",
        "auth": spec_data.get("auth") if spec_data else "unknown",
        "file_count": file_count,
        "directories": list(set(dirs)),
        "drift_detected": drift,
        "spec_matches_structure": not drift if spec_data else False,
        "risk_level": "low" if not drift else "medium"
    }

    report_path = os.path.join(metadata_dir, f"scan-report-{project_name}.md")
    report_content = f"""# Scan Report: {project_name}
Generated: {report['scan_date']}
Path: {project_path}

## Detection Results
- **Detected Framework:** {detected_fw or 'Unknown'}
- **Spec Framework:** {report['spec_framework'] or 'No spec found'}
- **Database:** {report['database']}
- **Authentication:** {report['auth']}
- **Total Files:** {report['file_count']}

## Directories
{chr(10).join(f'- `{d}/`' for d in sorted(report['directories'])) if report['directories'] else '- (none)'}

## Drift Analysis
- **Spec Matches Structure:** {report['spec_matches_structure']}
- **Drift Detected:** {report['drift_detected']}
- **Risk Level:** {report['risk_level'].upper()}

## Recommendations
"""
    if drift:
        report_content += "- Warning: Detected framework does not match original spec. Consider running /tetraspec-updateProject.\n"
    else:
        report_content += "- OK: Project structure matches original spec. No immediate action needed.\n"

    with open(report_path, "w", encoding="utf-8") as f:
        f.write(report_content)

    print(f"    [+] Generated Scan Report: TetraSpec/Legs/scan-report-{project_name}.md")
    print(f"[+] Scan complete. Framework: {detected_fw or 'Unknown'}, Drift: {drift}")
    return report

if __name__ == "__main__":
    pname = sys.argv[1] if len(sys.argv) > 1 else None
    scan_project(pname)

