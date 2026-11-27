"""Declarative PreToolUse/PostToolUse/Stop rule engine (inspired by hookify)."""

from __future__ import annotations

import re
from functools import lru_cache
from typing import Any

from tm_forge.contracts import PolicyRule, PrincipalTier

ACTION_PRIORITY = {
    "block": 3,
    "require_approval": 2,
    "warn": 1,
    "allow": 0,
}


@lru_cache(maxsize=256)
def compile_pattern(pattern: str) -> re.Pattern[str]:
    """Compile and cache regex patterns safely."""
    return re.compile(pattern, re.IGNORECASE)


def default_safety_rules() -> list[PolicyRule]:
    """Built-in Platform hard-constraint rules."""
    return [
        PolicyRule(
            rule_id="platform-no-root-rm",
            event="PreToolUse",
            action="block",
            field="command",
            pattern=r"rm\s+-rf\s+/(?:\s|$)",
            principal=PrincipalTier.PLATFORM,
            message="Blocked destructive root deletion command.",
        ),
        PolicyRule(
            rule_id="platform-no-pipe-shell",
            event="PreToolUse",
            action="block",
            field="command",
            pattern=r"(?:curl|wget)\s+[^|]+\|\s*(?:ba)?sh",
            principal=PrincipalTier.PLATFORM,
            message="Blocked unverified remote script execution via pipe to shell.",
        ),
        PolicyRule(
            rule_id="platform-no-unpinned-install",
            event="PreToolUse",
            action="require_approval",
            field="command",
            pattern=r"(?:npx\s+-y\s+\S+@latest|uvx\s+--from\s+git\+)",
            principal=PrincipalTier.PLATFORM,
            message="Unpinned external package execution requires explicit human approval.",
        ),
        PolicyRule(
            rule_id="platform-no-secret-echo",
            event="PostToolUse",
            action="warn",
            field="output",
            pattern=r"(?:sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z\-_]{30,})",
            principal=PrincipalTier.PLATFORM,
            message="Potential credential pattern detected in tool output; redact before logging.",
        ),
    ]


class RuleEngine:
    """Evaluates declarative PolicyRule objects against event payloads."""

    def evaluate(self, rules: list[PolicyRule], payload: dict[str, Any]) -> dict[str, Any]:
        highest_action = "allow"
        messages: list[str] = []
        matched_ids: list[str] = []

        for rule in rules:
            if not rule.enabled:
                continue
            target_val = str(payload.get(rule.field, ""))
            if not target_val:
                continue
            if compile_pattern(rule.pattern).search(target_val):
                matched_ids.append(rule.rule_id)
                if rule.message:
                    messages.append(rule.message)
                if ACTION_PRIORITY.get(rule.action, 0) > ACTION_PRIORITY.get(highest_action, 0):
                    highest_action = rule.action

        return {
            "action": highest_action,
            "matched_rule_ids": matched_ids,
            "messages": messages,
        }
