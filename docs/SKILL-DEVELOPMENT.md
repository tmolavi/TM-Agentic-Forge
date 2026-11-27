# Skill Development (`TM Skill Forge`)

## Creating a Skill

```python
from pathlib import Path
from tm_forge.builders import SkillForge
from tm_forge.contracts import PermissionLevel

forge = SkillForge()
spec, path = forge.create_skill_package(
    Path("skills"),
    name="repo-health",
    description="Audits repository tests and security hygiene",
    instructions="1. Inspect git status.\n2. Run pytest.\n3. Report findings.",
    permission_level=PermissionLevel.L0_READ_ONLY,
)
```

## Validating a Skill via CLI

```bash
python3 -m tm_forge vet-skill skills/repo-health/SKILL.md --license MIT --source local
```
