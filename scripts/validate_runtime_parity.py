#!/usr/bin/env python3
"""Check all six packaged projections, not live model behavior."""
import argparse, hashlib, json, zipfile
from pathlib import Path
import yaml
from lib.project_model import (normalize_capability_contract, normalize_artifact_contract,
                               normalize_workspace_state_contract, normalize_tool_contract)
ROOT=Path(__file__).resolve().parents[1]
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--version",default=(ROOT/"VERSION").read_text().strip())
    version=parser.parse_args().version.removeprefix("v")
    cfg=yaml.safe_load((ROOT/"gpt-project.yaml").read_text())
    canonical=(ROOT/"canonical/instructions.md").read_text().strip()
    specs={
        "chat": ("assistant/runtime-contract.json","assistant/instructions.md","knowledge/"),
        "claude_project": ("project/runtime-contract.json","project/instructions.md","project/knowledge/"),
        "claude_skills": ("runtime-contract.json","skills/architecture-analyzer/SKILL.md","skills/architecture-analyzer/references/"),
        "claude_plugin": ("runtime-contract.json","skills/architecture-analyzer/SKILL.md","skills/architecture-analyzer/references/"),
        "opencode": (".opencode/architecture-analyzer/runtime-contract.json","AGENTS.md",".opencode/architecture-analyzer/knowledge/"),
        "plugin": ("runtime-contract.json","skills/architecture-analyzer/SKILL.md","skills/architecture-analyzer/references/"),
    }
    dist=ROOT/"dist"
    manifest=json.loads((dist/"DELIVERY-MANIFEST.json").read_text())
    assert manifest["version"]==version
    contracts={"capabilities":normalize_capability_contract(cfg),"artifacts":normalize_artifact_contract(cfg),
               "workspace_state":normalize_workspace_state_contract(cfg),"tools":normalize_tool_contract(cfg)}
    expected={f"architecture-analyzer-project-{version}.zip"}
    sums=dict((name.strip(),digest) for digest,name in (line.split(None,1) for line in (dist/"SHA256SUMS.txt").read_text().splitlines() if line.strip()))
    for target,(contract_path,instr,refs) in specs.items():
        d=cfg["build_system"]["runtime_targets"][target]
        name=d["filename_pattern"].replace("<project-id>",cfg["project"]["id"]).replace("<version>",version)
        expected.add(name)
        with zipfile.ZipFile(dist/name) as z:
            assert canonical in z.read(instr).decode(), target
            snapshot=json.loads(z.read(contract_path))
            assert snapshot["runtime_id"]==d["runtime_id"]
            for key,val in contracts.items(): assert snapshot[key]==val,(target,key)
            for ref in (ROOT/"knowledge").glob("*.md"): assert z.read(refs+ref.name)==ref.read_bytes(),(target,ref.name)
            assert not any(n.endswith(".zip") or n.endswith("mcp.json") or n.endswith(".py") for n in z.namelist()),target
            assert z.read("VERSION").decode().strip()==version
    assert {p.name for p in dist.glob("*.zip")}==expected
    for name in expected:
        p=dist/name
        assert sums[name]==hashlib.sha256(p.read_bytes()).hexdigest(),name
        with zipfile.ZipFile(p) as z: assert z.testzip() is None,name
    print("STATIC RUNTIME PARITY AND RELEASE INTEGRITY: PASS (six runtimes)")
if __name__=="__main__": main()
