# Changelog

## [Unreleased]

## 2026-12-30

### Fixed
- An unknown team was given an invented 40-25 record.
- Live reports were built mostly from zeros. The live lookup is gone.

### Changed
- "MTTR" is now "failed deployment recovery", DORA's current name.

### Added
- This changelog.
- First architecture decision record: sample figures only, and labelled.
- Security policy.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.
- The dependency lock file is committed, checked in CI and refreshed.
