# Continuous integration

## Closest-to-RH Lean verification

Workflow: `.github/workflows/closest-to-rh.yml`

The workflow checks out `main` together with the exact private submodule commit
`d8004021983f45e22c4f1cc45e0bee8e8e665780`, verifies the symlink topology,
installs pinned Lean 4.33.0, obtains the pinned Mathlib cache, and compiles:

```text
SmollReemanian
SMOL
SMOL/ClosestToRHTypes.lean
SMOL/ClosestToRHAudit.lean
```

Configure repository secret:

```text
SMOLL_SOURCE_TOKEN
```

It must read both `randogelist/SMOL-REEMANIAN` and the private source repository
`randogelist/Smoll-Reemanian`.

The workflow is fail-closed and rejects `sorryAx` in the target audit log. It
does not convert a premise-bearing theorem into an unconditional proof.

Current status: configured, but target-side execution is unavailable because
GitHub has not assigned a runner.
