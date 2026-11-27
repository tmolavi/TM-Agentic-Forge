# Runtime Adapters

`TM-Agentic-Forge` strictly separates its three execution environments and never conflates Mac Local with Finland Linux.

| Adapter | Class | Target ID | Expected Host | Second Brain Namespace | Primary Capabilities |
|---|---|---|---|---|---|
| **Antigravity** | `AntigravityAdapter` | `antigravity` | Linux / macOS dev workstation | `antigravity` | Repo ops, testing, static analysis, `.agents/skills/` export, `AGENTS.md` < 22 KB guard |
| **Hermes Core** | `HermesCoreAdapter` | `hermes-core` | **Linux (Finland Server)** | `main-hermes` | Autonomous workflows, Hamzad bridge, cron/scheduled ops, `landlock_seccomp` sandbox |
| **Hermes Personal Desktop** | `HermesDesktopAdapter` | `hermes-personal-desktop` | **macOS (Mac Local)** | `desktop-hermes` | Personal workflows, local file ops, offline-capable tools, `macos_sandbox` |

## Checking Host Compatibility

```bash
python3 -m tm_forge check-env --target antigravity
python3 -m tm_forge check-env --target hermes-core --host linux
python3 -m tm_forge check-env --target hermes-desktop --host macos
```
