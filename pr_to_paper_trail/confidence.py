"""Deterministic evidence coverage scoring for scheduled digests."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class EvidenceCoverage:
    has_pull_request_context: bool = True
    has_issue_linkage: bool = False
    has_project_context: bool = False
    has_documentation_context: bool = False
    verification_completed: bool = False
    has_repository_instructions: bool = True
    intent_inferred_from_implementation_only: bool = False
    verification_unavailable: bool = False
    missing_external_context: bool = False


@dataclass(frozen=True)
class ConfidenceResult:
    level: str
    reason: str
    coverage_score: int
    signals: list[str]


def compute_coverage_score(coverage: EvidenceCoverage) -> int:
    """Compute a deterministic evidence coverage score from 0-100."""

    score = 0
    if coverage.has_repository_instructions:
        score += 10
    if coverage.has_pull_request_context:
        score += 10
    if coverage.has_issue_linkage:
        score += 20
    if coverage.has_project_context:
        score += 20
    if coverage.has_documentation_context:
        score += 15
    if coverage.verification_completed:
        score += 25

    if coverage.intent_inferred_from_implementation_only:
        score -= 10
    if coverage.verification_unavailable:
        score -= 10
    if coverage.missing_external_context:
        score -= 10

    return max(0, min(100, score))


def determine_confidence(coverage: EvidenceCoverage) -> ConfidenceResult:
    score = compute_coverage_score(coverage)
    signals: list[str] = []

    if coverage.has_issue_linkage:
        signals.append("issue linkage present")
    else:
        signals.append("issue linkage missing")

    if coverage.has_project_context:
        signals.append("project context available")
    else:
        signals.append("project context missing")

    if coverage.has_documentation_context:
        signals.append("documentation context found")
    else:
        signals.append("documentation context missing")

    if coverage.verification_completed:
        signals.append("verification completed")
    elif coverage.verification_unavailable:
        signals.append("verification unavailable")
    else:
        signals.append("verification not completed")

    if coverage.intent_inferred_from_implementation_only:
        signals.append("intent inferred from implementation only")

    if score >= 65:
        level = "high"
    elif score >= 35:
        level = "medium"
    else:
        level = "low"

    return ConfidenceResult(
        level=level,
        reason=_build_reason(level=level, coverage=coverage),
        coverage_score=score,
        signals=signals,
    )


def _build_reason(*, level: str, coverage: EvidenceCoverage) -> str:
    if level == "high":
        parts = []
        if coverage.has_issue_linkage:
            parts.append("issue linkage available")
        if coverage.has_project_context:
            parts.append("project context available")
        if coverage.has_documentation_context:
            parts.append("documentation context found")
        if coverage.verification_completed:
            parts.append("verification completed")
        return ", ".join(parts) or "strong evidence coverage available"

    if level == "medium":
        if not coverage.has_issue_linkage:
            return "missing issue linkage, but enough supporting context exists"
        if not coverage.has_project_context:
            return "partial project context; recommendations rely on repository and PR evidence"
        if not coverage.has_documentation_context:
            return "documentation targets inferred from repository and PR evidence"
        return "partial evidence coverage across repository and external context"

    parts = []
    if not coverage.has_issue_linkage:
        parts.append("no issue linkage")
    if coverage.missing_external_context or not coverage.has_project_context:
        parts.append("missing external context")
    if coverage.verification_unavailable or not coverage.verification_completed:
        parts.append("verification unavailable")
    if coverage.intent_inferred_from_implementation_only:
        parts.append("intent inferred from implementation only")
    return ", ".join(parts) or "limited evidence coverage"
