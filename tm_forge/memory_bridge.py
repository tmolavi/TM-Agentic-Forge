"""Non-destructive bridge to TM Second Brain (tm-second-brain).

Integrates with tm-second-brain via its documented MemoryAPI / stdio MCP
interface (`tm-brain mcp`) without duplicating its SQLite/Markdown storage.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Any

from tm_forge.contracts import RuntimeTarget


NAMESPACE_MAP: dict[RuntimeTarget, str] = {
    RuntimeTarget.ANTIGRAVITY: "antigravity",
    RuntimeTarget.HERMES_CORE: "main-hermes",
    RuntimeTarget.HERMES_DESKTOP: "desktop-hermes",
}


@dataclass
class SecondBrainBridge:
    """Adapter-safe bridge to TM Second Brain with strict environment isolation."""

    target: RuntimeTarget
    memory_api: Any | None = None
    _staging_log: list[dict[str, Any]] = field(default_factory=list, init=False, repr=False)

    @property
    def namespace(self) -> str:
        return NAMESPACE_MAP[self.target]

    def remember(
        self,
        title: str,
        body: str,
        *,
        project: str,
        source_agent: str,
        confidence: str = "unverified",
        tags: list[str] | None = None,
    ) -> dict[str, Any]:
        """Delegate memory write to tm-second-brain or emit an MCP-compatible envelope."""
        scoped_tags = sorted(set((tags or []) + [f"env:{self.namespace}", f"agent:{source_agent}"]))
        if self.memory_api is not None and hasattr(self.memory_api, "remember"):
            result = self.memory_api.remember(
                title,
                body,
                projects=[project],
                platforms=[self.namespace],
                source_agent=source_agent,
                origin=f"tm-forge:{self.namespace}",
                tags=scoped_tags,
            )
            return {"status": "delegated", "namespace": self.namespace, "result": str(result)}

        envelope = {
            "tool": "memory_remember",
            "namespace": self.namespace,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "arguments": {
                "title": title,
                "body": body,
                "scope": "project",
                "projects": [project],
                "platforms": [self.namespace],
                "confidence": confidence,
                "source_agent": source_agent,
                "tags": scoped_tags,
            },
        }
        self._staging_log.append(envelope)
        return {"status": "mcp_envelope_prepared", "namespace": self.namespace, "envelope": envelope}

    def recall(self, *, project: str, limit: int = 10) -> list[dict[str, Any]]:
        """Delegate recall to tm-second-brain filtered by environment namespace."""
        if self.memory_api is not None and hasattr(self.memory_api, "recall"):
            records = self.memory_api.recall(project=project, platforms=[self.namespace], limit=limit)
            return [
                {"id": getattr(r, "id", ""), "title": getattr(r, "title", ""), "namespace": self.namespace}
                for r in records
            ]
        return [
            item["arguments"]
            for item in self._staging_log
            if project in item["arguments"].get("projects", [])
        ][:limit]

    def search(self, query: str, *, project: str | None = None, limit: int = 10) -> list[dict[str, Any]]:
        """Delegate search to tm-second-brain."""
        if self.memory_api is not None and hasattr(self.memory_api, "search"):
            results = self.memory_api.search(query, project=project, platforms=[self.namespace], limit=limit)
            return [{"result": str(r), "namespace": self.namespace} for r in results]
        q_low = query.lower()
        matches = []
        for item in self._staging_log:
            args = item["arguments"]
            if project and project not in args.get("projects", []):
                continue
            if q_low in args["title"].lower() or q_low in args["body"].lower():
                matches.append(args)
        return matches[:limit]

    def health(self) -> dict[str, Any]:
        """Return bridge diagnostics without mutating Second Brain storage."""
        return {
            "bridge": "tm-second-brain",
            "namespace": self.namespace,
            "mode": "direct_api" if self.memory_api is not None else "mcp_stdio_envelope",
            "staged_envelopes": len(self._staging_log),
            "mcp_command": self.build_mcp_entry(),
        }

    def build_mcp_entry(self) -> dict[str, Any]:
        """Generate standard stdio MCP configuration for tm-second-brain."""
        return {
            "command": "tm-brain",
            "args": ["mcp"],
            "env": {"TM_BRAIN_ENV": self.namespace},
        }

    def export_mcp_json(self) -> str:
        return json.dumps({"mcpServers": {"tm-second-brain": self.build_mcp_entry()}}, indent=2)
