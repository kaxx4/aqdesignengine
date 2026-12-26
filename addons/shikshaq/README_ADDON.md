# Shikshaq addon (vendored)

A second brand on the AQ engine's rails: Shikshaq's design language, a weekly three-post planner, copy and layout gates. Node, self-contained, no dependency on the Python engine.

Source of truth is `Shikshaq/marketing` (kept local, never pushed to the Shikshaq repo by owner instruction). This copy is for AQ-side reference and reuse. If both change, diff before trusting either.

Run: `cd addons/shikshaq && npm install && node run-week.mjs --dry`.
The token self-test compares against Shikshaq's `src/index.css` when `SHIKSHAQ_REPO` points at a checkout, and against the snapshot in `engine/assets/shikshaq/source/` otherwise.

This copy is ahead of the source since 2026-12-26: a review of it fixed the week and timezone logic, the review-subject mapping, a hole in the number gate and the exit codes. Carry those back before the next sync.

Ideas worth lifting into AQ proper: the per-element WCAG measurement and text-on-text collision gate in `src/render.mjs`, the fact-traceability copy gate in `src/validate.mjs`, and the ledger-based rotation in `src/brain.mjs`.
