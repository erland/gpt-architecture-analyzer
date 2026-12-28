#!/usr/bin/env python3
import argparse, hashlib, subprocess, sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def snapshot():
    return {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (ROOT/"dist").iterdir() if p.is_file()}
p=argparse.ArgumentParser();p.add_argument("--version",default=(ROOT/"VERSION").read_text().strip());a=p.parse_args()
before=snapshot()
subprocess.run([sys.executable,str(ROOT/"scripts/build_distributions.py"),"--project-root",str(ROOT),"--version",a.version],check=True)
assert snapshot()==before,"Reproducibility failed"
print("REPRODUCIBILITY: PASS")
