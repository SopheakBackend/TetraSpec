#!/usr/bin/env python3
"""
TetraSpec Task Execution Engine
Manages executing tasks one at a time from task-XXX.md,
marking checkboxes, and enforcing single-task discipline.
"""

import os
import sys

def get_metadata_dir():
    return os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Legs")

def execute_next_task(target_name, base_dir=None):
    if base_dir is None:
        base_dir = get_metadata_dir()
        
    slug = target_name.lower().replace(" ", "-").replace("/", "-")
    task_file_path = os.path.join(base_dir, f"task-{slug}.md")
    
    if not os.path.exists(task_file_path):
        print(f"[-] Task file not found: {task_file_path}")
        return False
        
    with open(task_file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    next_task_idx = -1
    for i, line in enumerate(lines):
        if "- [ ]" in line:
            next_task_idx = i
            break
            
    if next_task_idx == -1:
        print("[+] All tasks are already completed!")
        return True
        
    task_line = lines[next_task_idx].strip()
    print(f"[*] Executing Next Task: {task_line[6:]}")
    
    # Simulate task completion
    lines[next_task_idx] = lines[next_task_idx].replace("- [ ]", "- [x]")
    
    with open(task_file_path, "w", encoding="utf-8") as f:
        f.writelines(lines)
        
    print(f"[+] Marked task as complete in TetraSpec/Legs/task-{slug}.md")
    return True

if __name__ == "__main__":
    tname = sys.argv[1] if len(sys.argv) > 1 else "comment-system"
    execute_next_task(tname)

