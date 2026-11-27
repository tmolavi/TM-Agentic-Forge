"""Base JSON-backed registry with SHA-256 checksums and rollback snapshots."""

from __future__ import annotations

import hashlib
import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def compute_checksum(payload: str) -> str:
    """Compute deterministic SHA-256 digest."""
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


class BaseRegistry:
    """Atomic, backup-aware JSON registry."""

    def __init__(self, store_path: Path | None = None) -> None:
        self.store_path = store_path
        self._items: dict[str, dict[str, Any]] = {}
        if self.store_path and self.store_path.exists():
            self._load()

    def _load(self) -> None:
        if not self.store_path:
            return
        data = json.loads(self.store_path.read_text(encoding="utf-8"))
        self._items = data.get("items", {})

    def create_backup(self) -> Path | None:
        """Create a timestamped backup before mutating an existing store."""
        if not self.store_path or not self.store_path.exists():
            return None
        ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        backup_path = self.store_path.with_name(f"{self.store_path.name}.{ts}.bak")
        shutil.copy2(self.store_path, backup_path)
        return backup_path

    def rollback(self, backup_path: Path) -> None:
        """Restore registry state from a backup snapshot."""
        if not self.store_path:
            raise ValueError("Cannot rollback an in-memory registry without store_path.")
        shutil.copy2(backup_path, self.store_path)
        self._load()

    def save(self) -> None:
        """Persist registry atomically after backing up existing state."""
        if not self.store_path:
            return
        self.store_path.parent.mkdir(parents=True, exist_ok=True)
        self.create_backup()
        tmp_path = self.store_path.with_suffix(".tmp")
        payload = {"version": "1.0", "items": self._items}
        tmp_path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")
        tmp_path.replace(self.store_path)

    def get(self, key: str) -> dict[str, Any] | None:
        return self._items.get(key)

    def list_keys(self) -> list[str]:
        return sorted(self._items.keys())

    def remove(self, key: str) -> bool:
        if key in self._items:
            del self._items[key]
            self.save()
            return True
        return False
