# Security Model

## 1. Seven-Gate External Capability Vetting

Every external skill or plugin must pass `SecurityTrustLayer` (`tm_forge/security/trust_layer.py`):
1. **Source Verification:** Must originate from `local` or an explicitly trusted prefix.
2. **License Verification:** Only `MIT`, `Apache-2.0`, `BSD-2-Clause`, `BSD-3-Clause`, `ISC`, `CC0-1.0`, and `Unlicense` are permitted. Unlicensed sources (`NONE`) are blocked.
3. **Static Security Inspection:** Scans for hardcoded API keys/tokens (`SEC001`–`SEC004`), `eval()`, `exec()`, `shell=True`, `rm -rf /`, and `curl | bash`.
4. **Permission Analysis:** Maps capabilities to `L0_READ_ONLY`, `L1_DRAFT_RECOMMEND`, or `L2_SENSITIVE_APPROVAL`.
5. **Dependency Analysis:** Blocks unpinned `@latest` and unpinned `git+https://` dependencies.
6. **Sandbox Execution Check:** Verifies host OS compatibility (e.g., Linux-only `landlock` skills cannot run on macOS).
7. **Human Approval Gate:** Any `L2_SENSITIVE_APPROVAL` skill or external MCP plugin requires `human_approved=True`.

## 2. Orchestrator Tool-Scope Linting

`lint_agent_tool_scope()` ensures orchestrator agents (`is_orchestrator=True`) never hold `write`, `edit`, `bash`, `mcp_*`, or messaging tools. Orchestrators must delegate via `HandoffRequest`.
