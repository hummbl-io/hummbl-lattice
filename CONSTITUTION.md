# CONSTITUTION.md - hummbl-lattice

**Status:** v0.1
**Steward:** HUMMBL Research Institute
**Approving human:** Reuben Bowlby
**Standard:** HUMMBL Repo Standard v0.1
**Source of record:** git

## 1. Identity

hummbl-io/hummbl-lattice - Domain-specific reasoning operator lattices. Validation, rating, and cohort tooling for the Domain120 framework. Published to PyPI as hummbl-lattice.

- **Class:** library
- **Visibility:** public
- **License:** Apache-2.0

## 2. Protected invariants

1. **Stdlib-only.** Zero third-party runtime dependencies. Python 3.11+.
2. **Deterministic.** Same input, same output. No randomness.
3. **Tuple-native.** Lattices serialize to canonical JSON with SHA-256 hashes.
4. **Stopping rule.** A Domain120 operator must describe a cognitive transformation, not a domain fact.
5. **Apache-2.0 license.** The license is Apache-2.0, unchanged.

## 3. Authority

- **Steward:** HUMMBL Research Institute
- **Approving human:** Reuben Bowlby
