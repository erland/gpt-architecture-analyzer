# Architecture Analyzer

Evidence-based source-code architecture analysis: repository inventories, grouped architecture views, Mermaid/ASCII diagrams, risks and recommendations.

Version 1.1.0 uses GPT Byggaren 1.7.1's canonical distribution engine. Six peer runtimes share the same instruction and ten Knowledge references. Custom GPT is retired as a build target; its original configuration is preserved in [historical documentation](docs/history/1.0.0/).

## Build and validate
Python 3 with PyYAML, jsonschema and pytest:
```bash
export PYTHONDONTWRITEBYTECODE=1
python3 scripts/lint_gpt_project.py
python3 -m pytest -q -p no:cacheprovider
python3 scripts/validate_instruction_adherence.py
python3 scripts/build_distributions.py --version "$(cat VERSION)"
python3 scripts/validate_distributions.py
python3 scripts/validate_generated_delivery.py --project-root . --require-current-targets --version "$(cat VERSION)"
python3 scripts/validate_runtime_parity.py --version "$(cat VERSION)"
python3 scripts/verify_reproducible_build.py --version "$(cat VERSION)"
```

The versioned ZIPs in `dist/` are project, chat, claude-project, claude-skills, claude-plugin, opencode and plugin. The build also supplies SHA256SUMS.txt and DELIVERY-MANIFEST.json. The installed canonical engine files are checked into this repository; no project-specific runtime Engine is required.

## Use
Read the entrypoint of the installed runtime and supply the target repository ZIP or workspace. File access is essential, whereas shell, code execution and web access are optional. If source access is absent, source-specific analysis must stop. The assistant's own files are not target evidence.

Chat: attach the chat ZIP, ask to read START-HERE.md, then attach the target ZIP. Claude Projects: follow the packaged README. Claude Skills: import the packaged skill directory. Claude Plugin and OpenAI Plugin: use their respective host installation flows. OpenCode: work with a separate target repository.

## GitHub
CI builds and validates the current version. Published release tags (vX.Y.Z) determine artifact versions. Host-level installation and model behavior require separate testing.
