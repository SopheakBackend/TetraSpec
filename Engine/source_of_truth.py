#!/usr/bin/env python3
"""
TetraSpec Source-of-Truth Engine
Generates Legs/feature-XXX.md or Legs/update-XXX.md containing user request,
grilling Q&A, impact analysis, affected code, dependencies, and risk assessment.
"""

import os
import sys
import json
from datetime import datetime

def get_metadata_dir():
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Legs")

def generate_source_of_truth(feature_name, framework, request_desc, qa_pairs, custom_context="", base_dir=None):
    if base_dir is None:
        base_dir = get_metadata_dir()
        
    slug = feature_name.lower().replace(" ", "-").replace("/", "-")
    file_name = f"feature-{slug}.md"
    file_path = os.path.join(base_dir, file_name)
    
    qa_markdown = ""
    if qa_pairs:
        for qa in qa_pairs:
            qa_markdown += f"Q: {qa['question']}\nA: {qa['answer']}\n\n"
    else:
        qa_markdown = "*(No grilling questions asked)*\n"
        
    content = f"""# Feature Specification: {feature_name}
Source Command: /tetraspec-addFeature
Framework: {framework.upper()}
Created: {datetime.now().isoformat()}
Status: Planned (Pending Task Breakdown)

## User Request
{request_desc}

## Grilling Q&A (Context Capture)
{qa_markdown}
## Custom Context (User Free Text)
{custom_context or '*(None provided)*'}

## Acceptance Criteria
- [ ] Feature implemented according to specifications
- [ ] All required files created/modified
- [ ] Dependencies updated correctly

## Affected Code — What Will Change
### Files to be Created
- `apps/{slug}/models.py`
- `apps/{slug}/views.py`
- `apps/{slug}/urls.py`

### Files to be Modified
- `myproject/urls.py` (Include new app URLs)
- `myproject/settings.py` (Add app to INSTALLED_APPS if backend)

### Files to be Deleted
- `(none)`

## Affected Modules
### Existing Modules Impacted
- Core routing and settings

### New Modules Needed
- `apps/{slug}`

## New Dependencies Required
| Package | Version | Purpose | Dependency File to Update |
|---------|---------|---------|---------------------------|
| `none` | — | — | framework dependency file |

## Risk Assessment
- **Level:** LOW
- **Details:** Isolated new module structure. No existing core logic modified except routing/settings.
"""

    os.makedirs(base_dir, exist_ok=True)
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"[+] Generated Source-of-Truth: TetraSpec/Legs/{file_name}")
    return file_path

if __name__ == "__main__":
    fn = sys.argv[1] if len(sys.argv) > 1 else "Comment System"
    fw = sys.argv[2] if len(sys.argv) > 2 else "django"
    desc = sys.argv[3] if len(sys.argv) > 3 else "Add comment section"
    generate_source_of_truth(fn, fw, desc, [])

