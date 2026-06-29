"""Scheduled digest validation and suppression helpers."""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator

from .confidence import ConfidenceResult, EvidenceCoverage, determine_confidence


@dataclass(frozen=True)
class PullRequestReview:
    number: int
    title: str
    state: str
    summary: str
    evidence: EvidenceCoverage


def load_json(path: Path) -> Any:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def validate_json(instance: Any, schema_path: Path) -> None:
    schema = load_json(schema_path)
    Draft202012Validator(schema).validate(instance)


def repository_is_actionable(repository_digest: dict[str, Any]) -> bool:
    return any(
        [
            bool(repository_digest.get("review_recommendations")),
            bool(repository_digest.get("documentation_signals")),
            bool(repository_digest.get("follow_on_work")),
            bool(repository_digest.get("blocked_work")),
            bool(repository_digest.get("approval_needed")),
            bool(repository_digest.get("repository_health_signals")),
            any(
                pr.get("state", "").lower() in {"open", "ready_for_review", "needs_review"}
                for pr in repository_digest.get("pull_requests", [])
            ),
        ]
    )


def digest_suppression_reason(repositories: list[dict[str, Any]]) -> tuple[bool, str]:
    if any(repository_is_actionable(repo) for repo in repositories):
        return False, "Actionable findings detected."
    return True, "No actionable findings detected during this review window."


def render_pr_summary(review: PullRequestReview) -> dict[str, Any]:
    confidence: ConfidenceResult = determine_confidence(review.evidence)
    return {
        "number": review.number,
        "title": review.title,
        "state": review.state,
        "summary": review.summary,
        "confidence": asdict(confidence),
    }


def load_repository_registry(registry_path: Path, schema_path: Path) -> dict[str, Any]:
    registry = load_json(registry_path)
    validate_json(registry, schema_path)
    return registry

