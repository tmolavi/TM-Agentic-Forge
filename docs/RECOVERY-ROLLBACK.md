# Recovery & Rollback

1. **Automatic Registry Backups:** Every `BaseRegistry.save()` call creates a timestamped `*.YYYYMMDDTHHMMSSZ.bak` file before atomically replacing the JSON store via `.tmp` rename.
2. **Programmatic Rollback:** Call `registry.rollback(backup_path)` to restore any prior snapshot.
3. **Zero-Disruption Guarantee:** `TM-Agentic-Forge` never mutates existing Hamzad, Hermes, or `tm-second-brain` databases or runtime installs.
