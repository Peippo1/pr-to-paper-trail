"""Deterministic repository health signal helpers."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class HealthSignal:
    kind: str
    summary: str
    evidence: list[str]
    metadata_complete: bool


def detect_stale_pr(*, pr_number: int, days_since_update: int | None, threshold_days: int) -> HealthSignal | None:
    if days_since_update is None:
        return HealthSignal(
            kind="stale_pr",
            summary=f"PR #{pr_number} stale check unavailable because update-age metadata is missing.",
            evidence=["update-age metadata unavailable"],
            metadata_complete=False,
        )
    if days_since_update < threshold_days:
        return None
    return HealthSignal(
        kind="stale_pr",
        summary=f"PR #{pr_number} has been inactive for {days_since_update} days.",
        evidence=[f"days since update: {days_since_update}", f"threshold: {threshold_days}"],
        metadata_complete=True,
    )


def detect_long_running_branch(*, branch_name: str, branch_age_days: int | None, threshold_days: int) -> HealthSignal | None:
    if branch_age_days is None:
        return HealthSignal(
            kind="long_running_branch",
            summary=f"Branch {branch_name} age check unavailable because branch-age metadata is missing.",
            evidence=["branch-age metadata unavailable"],
            metadata_complete=False,
        )
    if branch_age_days < threshold_days:
        return None
    return HealthSignal(
        kind="long_running_branch",
        summary=f"Branch {branch_name} has been open for {branch_age_days} days.",
        evidence=[f"branch age: {branch_age_days}", f"threshold: {threshold_days}"],
        metadata_complete=True,
    )


def detect_abandoned_work(*, item_name: str, days_since_activity: int | None, threshold_days: int) -> HealthSignal | None:
    if days_since_activity is None:
        return HealthSignal(
            kind="abandoned_work",
            summary=f"{item_name} abandonment check unavailable because activity metadata is missing.",
            evidence=["activity metadata unavailable"],
            metadata_complete=False,
        )
    if days_since_activity < threshold_days:
        return None
    return HealthSignal(
        kind="abandoned_work",
        summary=f"{item_name} appears inactive for {days_since_activity} days.",
        evidence=[f"days since activity: {days_since_activity}", f"threshold: {threshold_days}"],
        metadata_complete=True,
    )
