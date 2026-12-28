#!/usr/bin/env python3
from pathlib import Path
import runpy
root=Path(__file__).resolve().parents[1]
runpy.run_path(str(root/"tests/test_project.py"))["test_workflow_and_quality_gates"]()
print("WORKFLOW PARITY: PASS")
