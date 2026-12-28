#!/usr/bin/env python3
"""
TetraSpec Configuration Engine
Handles /tetraspec-changeDatabase and /tetraspec-toggleAuth.
Updates project configuration files and spec-XXX.json in TetraSpec/Legs/.
"""

import os
import sys
import json
from datetime import datetime

def get_metadata_dir():
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Legs")

def change_database(project_name, new_db="postgresql", base_dir=None):
    if base_dir is None:
        base_dir = get_metadata_dir()
        
    print(f"[*] Changing database for {project_name} to: {new_db}")
    
    # Update spec JSON
    spec_path = os.path.join(base_dir, f"spec-{project_name}.json")
    if os.path.exists(spec_path):
        with open(spec_path, "r", encoding="utf-8") as f:
            spec = json.load(f)
        spec["database"] = new_db
        with open(spec_path, "w", encoding="utf-8") as f:
            json.dump(spec, f, indent=2)
        print(f"    [+] Updated spec-{project_name}.json database -> {new_db}")
        
    # Generate config change record
    record_name = f"config-change-db-{project_name}.md"
    record_path = os.path.join(base_dir, record_name)
    content = f"""# Configuration Change: Database Migration
Project: {project_name}
New Database: {new_db.upper()}
Date: {datetime.now().isoformat()}

## Impact Analysis
- **Files Modified:** Settings configuration file (`settings.py`, `appsettings.json`, etc.)
- **Dependencies Added:** Database driver package for {new_db}
- **Risk Level:** MEDIUM (Requires driver installation and connection verification)
"""
    with open(record_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"    [+] Generated Config Record: TetraSpec/Legs/{record_name}")
    return True

def toggle_auth(project_name, auth_strategy="jwt", base_dir=None):
    if base_dir is None:
        base_dir = get_metadata_dir()
        
    print(f"[*] Toggling auth for {project_name} to strategy: {auth_strategy}")
    
    # Update spec JSON
    spec_path = os.path.join(base_dir, f"spec-{project_name}.json")
    if os.path.exists(spec_path):
        with open(spec_path, "r", encoding="utf-8") as f:
            spec = json.load(f)
        spec["auth"] = auth_strategy
        with open(spec_path, "w", encoding="utf-8") as f:
            json.dump(spec, f, indent=2)
        print(f"    [+] Updated spec-{project_name}.json auth -> {auth_strategy}")
        
    # Generate config change record
    record_name = f"config-change-auth-{project_name}.md"
    record_path = os.path.join(base_dir, record_name)
    content = f"""# Configuration Change: Authentication Enabled
Project: {project_name}
Auth Strategy: {auth_strategy.upper()}
Date: {datetime.now().isoformat()}

## Impact Analysis
- **Files Modified:** Routing (`urls.py`), Settings (`settings.py`), and Auth Middleware/Views
- **Dependencies Added:** Auth package corresponding to {auth_strategy}
- **Risk Level:** MEDIUM (Affects request pipeline and security access control)
"""
    with open(record_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"    [+] Generated Config Record: TetraSpec/Legs/{record_name}")
    return True

if __name__ == "__main__":
    action = sys.argv[1] if len(sys.argv) > 1 else "db"
    pname = sys.argv[2] if len(sys.argv) > 2 else "test_django_app"
    val = sys.argv[3] if len(sys.argv) > 3 else "postgresql"
    
    if action == "db":
        change_database(pname, val)
    elif action == "auth":
        toggle_auth(pname, val)

