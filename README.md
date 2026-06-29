# PR-to-Paper Trail

Reusable Codex workflow assets for reviewing pull requests, drafting the paper trail around them, and keeping all write actions behind explicit approval.

## What this repository contains

- [`pr_to_paper_trail/`](./pr_to_paper_trail): schemas, registry config, confidence logic, evidence helpers, and fixture evaluation
- [`skills/pr-to-paper-trail/SKILL.md`](./skills/pr-to-paper-trail/SKILL.md): Codex skill instructions for using the workflow consistently

## What it is for

PR-to-Paper Trail is designed for three modes:

1. Manual review for a specific PR
2. Scheduled digest mode for recurring multi-repo review
3. Approval mode for explicit human-approved write-backs

The workflow stays draft-first by default:

Observe -> Recommend -> Approve -> Act

Not:

Observe -> Act

## Install / use

### Package use

Clone the repository and run the fixture validation:

```bash
python3 -m pr_to_paper_trail.evaluate_fixtures
```

This validates:

- repository registry configuration
- scheduled digest schema compliance
- suppression behavior for empty runs
- deterministic confidence expectations
- stale and abandoned work fixture handling

### Codex skill use

If you want to install the reusable Codex skill:

1. Copy [`skills/pr-to-paper-trail/SKILL.md`](./skills/pr-to-paper-trail/SKILL.md) into your Codex skills directory or repository-local skills location.
2. Keep the `pr_to_paper_trail/` directory available alongside it.
3. Read and adapt the repository registry before using scheduled digest mode across your own repos.

## Repository structure

```text
pr_to_paper_trail/
  confidence.py
  digest.py
  evidence.py
  evaluate_fixtures.py
  fixtures/
  repository_registry.json
  repository_registry.schema.json
  scheduled_digest.schema.json
skills/
  pr-to-paper-trail/
    SKILL.md
```

## Release downloads

Each tagged release on GitHub provides a source `.zip` automatically. If you want a packaged install bundle later, that can be added as a separate release asset.
