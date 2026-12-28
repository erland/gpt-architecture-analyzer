# Project – Architecture Analyzer

The purpose and existing workflow are unchanged. The source of truth is `canonical/instructions.md`, containing the original instruction plus explicit evidence/access rules drawn from the existing reference layer and Plugin adapter.

A single Skill is appropriate: repository inventory, extraction, grouping, visualization, evidence/confidence and recommendations are successive parts of one analysis, not distinct workflows. The ten unchanged files under `knowledge/` are references. Guided model robustness applies; persistent state and runtime scripts are unnecessary.

Six peer runtimes share the capability, artifact, workspace/state and tool contracts in `gpt-project.yaml`. OpenCode keeps assistant resources separate from analyzed source; every host must supply target file access. No Custom GPT build or separate runtime Engine is required.

- Runtime parity: `runtime-parity.yaml`
- Test manifest: `tests/test-manifest.yaml`
- Status: `project-status.yaml`
- Plan: `docs/development-plan.md`
- Migration evidence: `docs/migration-1.1.0.md`
