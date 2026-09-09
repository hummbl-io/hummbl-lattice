# CLAUDE.md

## Project

**hummbl-lattice** - Domain-specific reasoning operator lattices for the Domain120 framework. Published to PyPI.

## Commands

`ash
pip install hummbl-lattice

# Validate a lattice
hummbl-lattice validate my_lattice.json

# Compute Fleiss' kappa
hummbl-lattice kappa ratings.csv

# Show lattice info
hummbl-lattice info my_lattice.json

# Run tests
python -m pytest tests/ -v
`

## Key Conventions

- Python 3.11+ required
- Zero third-party runtime dependencies (stdlib only)
- Deterministic: same input, same output
- Canonical JSON with SHA-256 hashes
- Stopping rule: operators describe cognitive transformations, not domain facts
- Conventional Commits
- AI agents may assist but must not be credited in commit metadata
