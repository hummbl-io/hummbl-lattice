# DOCTRINE.md - hummbl-lattice

**Status:** v0.1
**Steward:** HUMMBL Research Institute

## 1. Thesis

hummbl-lattice provides tools for building, validating, and rating Domain120 lattices - domain-specific reasoning operator sets that generalize TRIZ's 40-principle structure across arbitrary domains of practice. The core bet is that reasoning operators can be systematically specialized for specific domains and validated through inter-rater reliability.

## 2. Conceptual vocabulary

- **Lattice** - 20-40 reasoning operators organized into six families
- **LatticeOperator** - a reasoning operator with code, name, family, definition, base120_ancestor
- **CompositionMatrix** - matrix for composing operators
- **KappaCalculator** - Fleiss' kappa calculator (Severe Test 2)
- **Stopping rule** - operators must describe cognitive transformations, not domain facts

## 3. Design principles

1. **Stdlib-only.** Zero third-party runtime dependencies.
2. **Deterministic.** Same input, same output.
3. **Tuple-native.** Canonical JSON with SHA-256 hashes.
4. **Severe tests.** Three severe tests: Flat-Bag, Rater-Reliability, Adversarial Null.

## 4. Boundaries

Out of scope: Base120 canonical registry (lives in base120 repo), governance primitives (lives in hummbl-governance), runtime agent execution.

## 5. Open questions

- How should lattices handle cross-domain operator reuse?
- What is the minimum rater count for reliable kappa calculation?
