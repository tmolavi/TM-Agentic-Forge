# Third-Party Notices & Upstream Attributions

`TM-Agentic-Forge` original source code is licensed under the **MIT License** (see `LICENSE`).
This project was architected following a comprehensive Phase 1 engineering audit of seven official Anthropic repositories. No third-party source code is relicensed without permission; all reusable patterns are implemented cleanly with explicit attribution to their upstream repositories and exact audited commit hashes.

| Upstream Repository | Audited Commit Hash | Upstream License | Patterns / Concepts Referenced |
|---|---|---|---|
| `anthropics/claude-plugins-official` | `0fbfda5a91f4adc311daca25acc99132f40f0b6e` | Apache-2.0 | Declarative `PreToolUse`/`PostToolUse`/`Stop` rule engine (`hookify`), static security & diff pattern checks (`security-guidance`), CWE/SARIF & Linux Landlock/seccomp sandboxing (`claude-security`), automated skill evaluation loop (`skill-creator`), plugin manifest validation (`plugin-dev`), session-isolated continuation loop (`ralph-loop`) |
| `anthropics/financial-services` | `3e32c2287dcb637c184c01cc0ad82d6af7e9bb0f` | Apache-2.0 | Harness-side `output_schema` validation (`validate.py`), multi-agent cookbook dry-run CI (`test-cookbooks.sh`, `check.py`), cross-agent `handoff_request` orchestration (`orchestrate.py`), semantic version bump patterns |
| `anthropics/claude-for-legal` | `4a6c651889c97cc9140580363c73e0eb17379c2b` | Apache-2.0 | Orchestrator least-privilege tool-scope linter (`lint-tool-scope.py`), `handoff_request` leaf delegation, connector provenance & anti-prompt-injection rules (`CONNECTORS.md`) |
| `anthropics/claudes-c-compiler` | `6f1b99acb2f4ec2414592136c2009fe7713deec3` | CC0-1.0 | File-backed autonomous engineering queues (`current_tasks/`, `ideas/`), module-local `README.md` invariant contracts |
| `anthropics/launch-your-agent` | `d5d0ffbca3abe857478165a7c48f4cfc39a50920` | Apache-2.0 | Interview -> Build-Sheet -> Launch -> Outcome Grading -> Scheduled Deployment lifecycle (`cma-primitives.md`) |
| `anthropics/claude-constitution` | `84fa9a2711837780ffdddf9d9f32820c92f92ede` | CC0-1.0 | Principal hierarchy (Platform > Operator > User), hard safety constraints, corrigibility, epistemic autonomy |
| `anthropics/original_performance_takehome` | `5452f74bd977807ac2e74f3d29432b9df6f25197` | **No License (All Rights Reserved)** | **No source code copied.** Conceptual benchmark methodology only (frozen evaluation oracle + deterministic cycle/latency scoring) |

> **Policy Note:** `anthropics/original_performance_takehome` contains no `LICENSE` file; therefore zero code from that repository is included or derived.
