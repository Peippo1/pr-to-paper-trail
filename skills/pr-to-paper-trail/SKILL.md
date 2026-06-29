# PR-to-Paper Trail

Use this skill when you need a reusable, higher-trust PR-to-Paper Trail workflow with deterministic scheduled-digest helpers.

## What this skill provides

- scheduled-digest JSON schema with suppression outcomes and multi-repository grouping
- repository registry with ownership, tracker mapping, review windows, and health thresholds
- deterministic evidence-coverage scoring for digest confidence
- fixture-based validation for empty runs, stale work, and mixed-confidence reviews

## Required files

Read these files before using the helpers:

1. `../../pr_to_paper_trail/scheduled_digest.schema.json`
2. `../../pr_to_paper_trail/repository_registry.json`
3. `../../pr_to_paper_trail/repository_registry.schema.json`
4. `../../pr_to_paper_trail/confidence.py`
5. `../../pr_to_paper_trail/evidence.py`
6. `../../pr_to_paper_trail/digest.py`
7. the target repository's own workflow or instructions file if one exists

## How to use

### Validate the repository registry and digest fixtures

Run:

```bash
python3 -m pr_to_paper_trail.evaluate_fixtures
```

This validates:

- the repository registry against its schema
- the scheduled-digest fixtures against the digest schema
- deterministic suppression behavior
- deterministic confidence-level expectations
- deterministic stale and abandoned-work signal rules when metadata is present

### Confidence guidance

Use `pr_to_paper_trail/confidence.py` for scheduled digests instead of free-form confidence language.

The score is deterministic and based on:

- issue linkage
- project context
- documentation context
- verification coverage
- penalties for inferred intent, missing external context, and unavailable verification

### Multi-repository guidance

Use `pr_to_paper_trail/repository_registry.json` as the source of truth for:

- repository names and local paths
- owners
- tracker mappings
- documentation targets
- review windows
- stale and abandoned thresholds

Do not hardcode those values in prompts when the registry is available.

## Output discipline

- Keep scheduled digests suppressed when no actionable findings exist.
- Keep repository health signals advisory only.
- Keep write actions behind explicit human approval.
- Use the scheduled digest schema when a machine-readable output is needed.
