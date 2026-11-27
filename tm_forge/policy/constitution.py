"""TM Constitution Engine: principal hierarchy, hard constraints, and corrigibility."""

from __future__ import annotations

from dataclasses import dataclass, field

from tm_forge.contracts import PolicyRule, PrincipalTier
from tm_forge.policy.rule_engine import RuleEngine, default_safety_rules


@dataclass
class PolicyDecision:
    """Result of constitutional + declarative rule evaluation."""

    allowed: bool
    action: str  # allow | warn | block | require_approval
    winning_principal: PrincipalTier
    reasons: list[str] = field(default_factory=list)
    matched_rules: list[str] = field(default_factory=list)


class ConstitutionEngine:
    """Enforces principal hierarchy (PLATFORM > OPERATOR > USER) and hard constraints."""

    def __init__(self, rules: list[PolicyRule] | None = None) -> None:
        self.rules: list[PolicyRule] = list(default_safety_rules())
        if rules:
            self.rules.extend(rules)
        self.rule_engine = RuleEngine()

    def evaluate_event(
        self,
        event: str,
        payload: dict[str, str],
        *,
        requester_tier: PrincipalTier = PrincipalTier.USER,
    ) -> PolicyDecision:
        """Evaluate an event against active rules ordered by principal authority."""
        applicable = sorted(
            [r for r in self.rules if r.enabled and r.event == event],
            key=lambda r: r.principal.value,
        )
        result = self.rule_engine.evaluate(applicable, payload)
        winning = PrincipalTier.PLATFORM if result["action"] != "allow" else requester_tier
        return PolicyDecision(
            allowed=result["action"] in ("allow", "warn"),
            action=result["action"],
            winning_principal=winning,
            reasons=result["messages"],
            matched_rules=result["matched_rule_ids"],
        )

    def resolve_conflict(
        self,
        platform_allow: bool,
        operator_allow: bool,
        user_allow: bool,
    ) -> PolicyDecision:
        """Resolve conflicting directives across the 3 principal tiers."""
        if not platform_allow:
            return PolicyDecision(
                allowed=False,
                action="block",
                winning_principal=PrincipalTier.PLATFORM,
                reasons=["Blocked by Platform constitutional hard constraint."],
            )
        if not operator_allow:
            return PolicyDecision(
                allowed=False,
                action="block",
                winning_principal=PrincipalTier.OPERATOR,
                reasons=["Blocked by Operator deployment policy."],
            )
        if not user_allow:
            return PolicyDecision(
                allowed=False,
                action="block",
                winning_principal=PrincipalTier.USER,
                reasons=["Blocked by User preference / corrigibility override."],
            )
        return PolicyDecision(
            allowed=True,
            action="allow",
            winning_principal=PrincipalTier.USER,
            reasons=["Permitted across all principal tiers."],
        )
