# CHANGELOG

## Unreleased · 2026-12-13

- Use a version indicator when pooling earlier sessions. Both runners now use the same participant hash and Python shuffle. The single-character instrument was replaced by 手风琴 to prevent cue leakage. Arithmetic prompts hide the sum. Only Return-submitted words are scored as correct. A timeout preserves the typed text for inspection. Passive study rows have no correctness score. QA and sampler simulations use explicitly marked synthetic text supplied by the task responder. The scripted profile tests blank submissions. They do not test human text entry.

## [0.1.0] - 2026-08-23

### Added

- Added the literature-derived four-phase retrieval-practice paradigm.
- Added deterministic cross-phase Rp+/Rp-/Nrp counterbalancing and output ordering.
- Added Chinese category-exemplar materials with unique first-character cues.
- Added StimUnit-based editable typed recall, arithmetic parity distractor trials,
  structured triggers, QA, scripted simulation, and sampler simulation profiles.
- Added complete reference, parameter, stimulus, and paradigm-logic evidence artifacts.

### Changed

- Adapted English taxonomic exemplars to Chinese while preserving unique stem cues.
- Adapted the unspecified filled delay activity to fixed-duration arithmetic parity trials.

### Fixed

- None in the initial release.
