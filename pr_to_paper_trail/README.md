# PR-to-Paper Trail package

This package contains the reusable assets behind PR-to-Paper Trail Scheduled Digest Mode.

## Included assets

- `scheduled_digest.schema.json` defines the machine-readable digest contract
- `repository_registry.json` defines repository ownership, tracker mappings, review windows, documentation targets, and health thresholds
- `repository_registry.schema.json` validates the repository registry shape
- `confidence.py` provides deterministic evidence-coverage scoring
- `evidence.py` provides deterministic repository-health signal helpers
- `digest.py` provides suppression and validation helpers
- `evaluate_fixtures.py` validates fixtures and registry configuration
- `fixtures/` contains sample digests for empty runs, stale work, and mixed confidence

## Validation

Run the fixture suite with:

```bash
python3 -m pr_to_paper_trail.evaluate_fixtures
```

## Output principles

- suppress the digest when there are no actionable findings
- keep repository health signals advisory only
- separate inspected facts, recommendations, unknowns, and approval-gated actions
- keep all write-backs behind explicit human approval
