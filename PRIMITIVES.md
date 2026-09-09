# PRIMITIVES.md - hummbl-lattice

## Six Families

| Code | Family | Description |
|------|--------|-------------|
| P | Perspective | Reason from a specific viewpoint or framing |
| IN | Inversion | Reverse the problem or assumption |
| CO | Composition | Combine multiple approaches |
| DE | Decomposition | Break into independent parts |
| RE | Recursion | Apply the same move recursively |
| SY | Synthesis | Find leverage points or emergent patterns |

## Core Classes

| Class | Description |
|-------|-------------|
| Lattice | Container for 20-40 reasoning operators |
| LatticeOperator | Single operator with code, name, family, definition, base120_ancestor |
| LatticeValidator | 11 ratification checks |
| KappaCalculator | Fleiss' kappa (Severe Test 2) |
| CompositionMatrix | Operator composition |

## CLI Commands

| Command | Purpose |
|---------|---------|
| hummbl-lattice validate <lattice.json> | Validate a lattice |
| hummbl-lattice kappa <ratings.csv> | Compute Fleiss' kappa |
| hummbl-lattice info <lattice.json> | Show lattice info |

## Severe Tests

| Test | Question | Tool |
|------|----------|------|
| Flat-Bag | Does typed structure add information? | Structural analysis |
| Rater-Reliability | Can raters distinguish reasoning from knowledge? | KappaCalculator |
| Adversarial Null | Are operators genuinely domain-specific? | Cross-contamination test |
