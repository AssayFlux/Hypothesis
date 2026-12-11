# Repository operating rules

These rules apply to every contributor, automation, and maintenance task in this repository.

## 1. Canonical branch — Alpha only

- `Alpha` is the default branch and the only branch on which repository commits may be created.
- Make every change directly on `Alpha`. Before editing, verify that the checked-out/current target is `Alpha` and that the expected base commit is still its HEAD.
- Do not create, push, commit to, or use temporary, feature, development, release, staging, or personal branches.
- Do not open pull requests or use pull-request branches for repository changes. A review may be performed before a direct commit, but the resulting commit must target `Alpha`.
- GitHub Actions that publish repository changes must push explicitly to `refs/heads/Alpha`; never push to a dynamically inferred branch or another ref.
- If `Alpha` has advanced since inspection, stop and re-read the current files and HEAD. Do not force-push, rewrite history, or overwrite another commit.

## 2. Commit discipline

- Commit only a coherent, reviewed change with a descriptive message.
- Keep generated outputs, source changes, tests, and documentation consistent.
- Never commit secrets, credentials, tokens, private keys, personal data, temporary files, caches, or unreviewed build artifacts.
- Preserve unrelated files and history. No destructive bulk moves or renames without an explicit task and a before/after inventory.
- Do not claim a change is complete until the resulting Alpha commit and changed paths have been verified.

## 3. Required checks

- Run the narrow tests for the changed component and the relevant repository-wide regression suite.
- For mathematical work, distinguish analytic proof from numerical regression, simulation, and physical validation. A passing test is not proof of a theorem.
- For manuscripts, check source-to-output consistency, citation/reference mapping, bibliography metadata, PDF generation, text extraction, and rendered-page inspection.
- A failed, skipped, pending, or unavailable check must be reported as such; never describe it as passing.
- Generated PDFs may be synchronized only by the dedicated workflow after a successful build of the exact current Alpha source commit.

## 4. Repository layout

- Keep the existing SABNAM research project under `SABNAM/`.
- Keep GitHub Actions definitions under the root `.github/workflows/` directory.
- Place future independent mathematical papers/research in separate, clearly named root-level directories; do not mix them into `SABNAM/` unless explicitly requested.

## 5. Reporting

Every audit or maintenance report must state:
- the exact Alpha HEAD inspected and the resulting commit SHA, if changed;
- files changed and the reason for each;
- checks run and exact outcomes;
- unresolved issues and any verification that could not be performed.

Do not claim publication readiness, novelty, exhaustive correctness, or physical validity without the corresponding independent evidence.

## 6. Platform enforcement status

This file is the repository's contributor policy. It does not itself prevent a GitHub user with write permission from creating another branch or pushing elsewhere. Repository branch protection/rulesets must separately be configured in GitHub settings to enforce that restriction server-side. Until that is configured and verified, treat Alpha-only as a mandatory project rule and explicitly report the platform-enforcement gap.
