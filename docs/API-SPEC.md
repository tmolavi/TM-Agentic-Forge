# API Specification (`tm_forge`)

## Core Protocols (`tm_forge/contracts.py`)
- `MemoryBridgeProtocol`: `namespace`, `remember(...)`, `recall(...)`, `search(...)`, `health()`
- `RuntimeAdapterProtocol`: `target`, `expected_host`, `validate_environment(...)`, `export_skill(...)`, `render_agent_config(...)`, `build_mcp_config(...)`, `run_health_check()`

## CLI Commands (`python3 -m tm_forge`)
- `tm_forge eval [--out PATH]` — Run 8-suite evaluation benchmarks
- `tm_forge check-env --target {antigravity,hermes-core,hermes-desktop} [--host {linux,macos,unknown}]`
- `tm_forge vet-skill PATH [--license LIC] [--source URL]`
