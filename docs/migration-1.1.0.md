# Migration 1.0.0 → 1.1.0

Source: erland/gpt-architecture-analyzer at b371e2fd42508e2c9b8c6fab00e1ec99f4a72629 (48 blobs, fetched and verified against Git blob hashes).
Builder: installed GPT Byggaren 1.7.1; direct engine detector and 63-file integrity/installer/six-target smoke self-test passed.

## Reviewed decisions
- Safe copy migration requested review of old openai_plugin mapping; mapped it to plugin and preserved the required host repository/file access gate in canonical behavior for all hosts.
- Build-only scripts are not runtime tools; no project Engine generated.
- Keep a single monolithic analysis instruction with one Skill and explicit ten references; no new behavioral split. Original instruction retained verbatim as prefix, with access/evidence/clutter rules consolidated from existing references. Knowledge remains byte-identical.
- Existing legacy Custom GPT configuration and setup, portable entrypoint, former development plan and status preserved in docs/history/1.0.0. Historical paths and claims refer to that version.
- Installed canonical builder/validators replace former local build and lint logic. Project-specific instruction-adherence and hygiene validators retained. Runtime parity, workflow and reproducibility checks updated to new packages; old redundant release validator replaced by canonical generated-delivery guard plus parity/checksum/CRC tests.
- No separate runtime Engine; no embedded ZIPs. Version 1.1.0 denotes this backward-compatible behavior / distribution update; project and distribution ID remains architecture-analyzer (no gpt- prefix).
- Canonical engine is installed unchanged into scripts/ and templates/ as a version-pinned checked-in build dependency, so CI does not need to fetch a separate release ZIP.

Host tests, live model evals, and remote GitHub Actions remain outstanding.

Local verification: canonical lint 0 errors/0 warnings; 11 deterministic test functions invoked directly; five eval definitions validated; project hygiene, canonical build/validation, all six runtime contracts and references, checksum/CRC, reproducibility, simulated release version 1.1.1 passed. Pytest is configured for CI but unavailable locally (tests have no fixtures). Actual host tests remain open.
