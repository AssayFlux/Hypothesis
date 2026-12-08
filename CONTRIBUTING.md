# Contribution and Change Protocol

**Research version:** `v0.1.0`

This repository is author-controlled. Contributions are not accepted by opening branches or pull requests. The canonical work is maintained directly on `Alpha`.

## Before changing mathematics

1. Read [GOVERNANCE.md](GOVERNANCE.md) and [STATUS_BOARD.md](STATUS_BOARD.md).
2. Inspect the latest remote `Alpha` commit.
3. Identify the exact theorem, formula IDs and dependent documents.
4. Check the definitions, conventions and prior-art references.
5. State the intended mathematical change before editing.

## Required record for a new claim

Every new claim must include:
- stable identifier and exact statement;
- all hypotheses, domains, quantifiers and regularity assumptions;
- definitions and conventions for every symbol;
- complete derivation/proof;
- degenerate and boundary cases;
- independent verification of critical steps;
- prior-art comparison and novelty status;
- internal mathematical cross-references and external bibliography;
- affected files and status-board changes.

## Correction protocol

Never silently replace an equation or proof. Add a correction note containing:
1. previous expression or claim;
2. corrected expression or claim;
3. exact reason the previous version failed;
4. downstream results affected;
5. files and theorem statuses updated;
6. verification performed.

## Commit protocol

- Direct commit to `Alpha` only.
- One logical research change per commit.
- No force push, history rewrite, branch creation, or pull request.
- Verify the resulting remote branch head and fetch the changed files after every commit.
- If verification fails, stop; do not claim success.

## Review standard

A theorem is not ready for publication merely because the repository says PROVED. The proof must be self-contained, independently checked, correctly cited, and scoped exactly as stated. Numerical evidence and AI-generated text are not proof.
