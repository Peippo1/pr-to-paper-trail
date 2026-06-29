"""Run fixture-based validations for scheduled digests."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

from .confidence import EvidenceCoverage
from .digest import (
    PullRequestReview,
    digest_suppression_reason,
    load_repository_registry,
    load_json,
    render_pr_summary,
    validate_json,
)


@dataclass(frozen=True)
class FixtureResult:
    name: str
    passed: bool
    detail: str


def evaluate_fixture(path: Path, digest_schema_path: Path) -> FixtureResult:
    payload = load_json(path)
    validate_json(payload["digest"], digest_schema_path)

    suppressed, reason = digest_suppression_reason(payload["digest"]["repositories"])
    expected = payload["expected"]
    if suppressed != expected["suppressed"]:
        return FixtureResult(
            name=path.name,
            passed=False,
            detail=f"suppression mismatch: expected {expected['suppressed']}, got {suppressed}",
        )

    if reason != expected["suppression_reason"]:
        return FixtureResult(
            name=path.name,
            passed=False,
            detail=f"reason mismatch: expected {expected['suppression_reason']!r}, got {reason!r}",
        )

    for check in expected.get("confidence_checks", []):
        review = _fixture_review(check)
        actual = render_pr_summary(review)["confidence"]["level"]
        if actual != check["expected_level"]:
            return FixtureResult(
                name=path.name,
                passed=False,
                detail=f"confidence mismatch for PR #{check['number']}: expected {check['expected_level']}, got {actual}",
            )

    return FixtureResult(name=path.name, passed=True, detail="ok")


def _fixture_review(check: dict[str, Any]) -> PullRequestReview:
    coverage_fields = {
      key: value
      for key, value in check["coverage"].items()
      if key
      not in {"number", "title", "state", "summary"}
    }
    return PullRequestReview(
        number=check["coverage"]["number"],
        title=check["coverage"]["title"],
        state=check["coverage"]["state"],
        summary=check["coverage"]["summary"],
        evidence=EvidenceCoverage(**coverage_fields),
    )


def evaluate_all(base_path: Path) -> list[FixtureResult]:
    digest_schema_path = base_path / "scheduled_digest.schema.json"
    registry_path = base_path / "repository_registry.json"
    registry_schema_path = base_path / "repository_registry.schema.json"

    load_repository_registry(registry_path, registry_schema_path)

    fixture_dir = base_path / "fixtures"
    results = []
    for fixture_path in sorted(fixture_dir.glob("*.json")):
        results.append(evaluate_fixture(fixture_path, digest_schema_path))
    return results


def main() -> int:
    base_path = Path(__file__).resolve().parent
    results = evaluate_all(base_path)
    failures = [result for result in results if not result.passed]
    for result in results:
        print(f"{result.name}: {result.detail}")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())

